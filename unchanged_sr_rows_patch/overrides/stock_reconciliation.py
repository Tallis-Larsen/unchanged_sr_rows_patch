import frappe
from frappe import _
from frappe.utils import cint, flt


class StockReconciliationPatch:
	"""Mixin that overrides three StockReconciliation methods to support the
	'remove_unchanged_stock_reconciliation_entries' Stock Settings toggle.

	When the setting is disabled, unchanged rows are kept instead of stripped,
	and cancellation is scoped to rows that actually generated Stock Ledger Entries.
	"""

	def remove_items_with_no_change(self):
		from erpnext.stock.doctype.inventory_dimension.inventory_dimension import get_inventory_dimensions
		from erpnext.stock.doctype.stock_reconciliation.stock_reconciliation import (
			EmptyStockReconciliationItemsError,
			get_stock_balance_for,
		)
		from erpnext.stock.stock_ledger import get_stock_value_difference

		"""Remove items if qty or rate is not changed"""
		self.difference_amount = 0.0

		remove_unchanged = frappe.db.get_single_value(
			"Stock Settings", "remove_unchanged_stock_reconciliation_entries"
		)

		def _changed(item):
			if item.current_serial_and_batch_bundle:
				bundle_data = frappe.get_all(
					"Serial and Batch Bundle",
					filters={"name": item.current_serial_and_batch_bundle},
					fields=["total_qty as qty", "avg_rate as rate"],
				)[0]

				bundle_data.qty = abs(bundle_data.qty)
				self.calculate_difference_amount(item, bundle_data)

				return True

			inventory_dimensions_dict = {}
			if not item.batch_no and not item.serial_no:
				for dimension in get_inventory_dimensions():
					if item.get(dimension.get("fieldname")):
						inventory_dimensions_dict[dimension.get("fieldname")] = item.get(
							dimension.get("fieldname")
						)

			item_dict = get_stock_balance_for(
				item.item_code,
				item.warehouse,
				self.posting_date,
				self.posting_time,
				batch_no=item.batch_no,
				inventory_dimensions_dict=inventory_dimensions_dict,
				row=item,
				company=self.company,
			)

			if (
				not item_dict.get("qty")
				and not item.qty
				and not item.valuation_rate
				and not item.current_qty
			):
				difference_amount = get_stock_value_difference(
					item.item_code, item.warehouse, self.posting_date, self.posting_time, self.name
				)

				if abs(difference_amount) > 0:
					return True

			rate_precision = item.precision("valuation_rate")
			rate = flt(item_dict.get("rate"), rate_precision)
			valuation_rate = flt(item.valuation_rate, rate_precision) if item.valuation_rate else None
			if (
				(item.qty is None or item.qty == item_dict.get("qty"))
				and (valuation_rate is None or valuation_rate == rate)
				and (not item.serial_no or (item.serial_no == item_dict.get("serial_nos")))
				and remove_unchanged
			):
				return False
			else:
				# set default as current rates
				if item.qty is None:
					item.qty = item_dict.get("qty")

				if item.valuation_rate is None:
					item.valuation_rate = item_dict.get("rate")

				if item_dict.get("serial_nos"):
					item.current_serial_no = item_dict.get("serial_nos")
					if self.purpose == "Stock Reconciliation" and not item.serial_no and item.qty:
						item.serial_no = item.current_serial_no

				item.current_qty = item_dict.get("qty")
				item.current_valuation_rate = item_dict.get("rate")
				self.calculate_difference_amount(item, item_dict)
				return True

		items = list(filter(lambda d: _changed(d), self.items))

		if not items:
			frappe.throw(
				_("None of the items have any change in quantity or value."),
				EmptyStockReconciliationItemsError,
			)

		elif len(items) != len(self.items):
			self.items = items
			self.change_idx = True

	def update_stock_ledger(self, allow_negative_stock=False):
		"""find difference between current and expected entries
		and create stock ledger entries based on the difference"""
		from erpnext.stock.stock_ledger import get_previous_sle

		sl_entries = []
		for row in self.items:
			if not row.qty and not row.valuation_rate and not row.current_qty:
				self.make_adjustment_entry(row, sl_entries)
				continue

			item = frappe.get_cached_value(
				"Item", row.item_code, ["has_serial_no", "has_batch_no"], as_dict=1
			)

			if item.has_serial_no or item.has_batch_no:
				self.get_sle_for_serialized_items(row, sl_entries)
			else:
				if row.serial_and_batch_bundle:
					frappe.throw(
						_(
							"Row #{0}: Item {1} is not a Serialized/Batched Item. It cannot have a Serial No/Batch No against it."
						).format(row.idx, frappe.bold(row.item_code))
					)

				previous_sle = get_previous_sle(
					{
						"item_code": row.item_code,
						"warehouse": row.warehouse,
						"posting_date": self.posting_date,
						"posting_time": self.posting_time,
					}
				)

				if previous_sle:
					if row.qty in ("", None):
						row.qty = previous_sle.get("qty_after_transaction", 0)

					if row.valuation_rate in ("", None):
						row.valuation_rate = previous_sle.get("valuation_rate", 0)

				if row.qty and not row.valuation_rate and not row.allow_zero_valuation_rate:
					frappe.throw(
						_("Valuation Rate required for Item {0} at row {1}").format(row.item_code, row.idx)
					)

				if (
					previous_sle
					and row.qty == previous_sle.get("qty_after_transaction")
					and (row.valuation_rate == previous_sle.get("valuation_rate") or row.qty == 0)
				) or (not previous_sle and not row.qty):
					continue

				sl_entries.append(self.get_sle_for_items(row))

		if sl_entries:
			if not allow_negative_stock:
				allow_negative_stock = cint(
					frappe.db.get_single_value("Stock Settings", "allow_negative_stock")
				)

			self.make_sl_entries(sl_entries, allow_negative_stock=allow_negative_stock)
		elif self.docstatus == 1:
			remove_unchanged = frappe.db.get_single_value(
				"Stock Settings", "remove_unchanged_stock_reconciliation_entries"
			)
			if not remove_unchanged:
				frappe.throw(
					_(
						"Cannot submit Stock Reconciliation: no items have any change in quantity or value, "
						"so no stock ledger entries would be created."
					)
				)
			else:
				frappe.throw(
					_(
						"No stock ledger entries were created. Please set the quantity or valuation rate "
						"for the items properly and try again."
					)
				)

	def make_sle_on_cancel(self):
		sl_entries = []

		rows_with_sle = set(
			frappe.db.get_all(
				"Stock Ledger Entry",
				filters={"voucher_no": self.name, "is_cancelled": 0},
				pluck="voucher_detail_no",
			)
		)

		has_serial_no = False
		for row in self.items:
			if row.name not in rows_with_sle:
				continue

			sl_entries.append(self.get_sle_for_items(row))
			if row.serial_and_batch_bundle and row.current_serial_and_batch_bundle:
				sl_entries.append(self.get_sle_for_items(row, current_bundle=False))

		if sl_entries:
			if has_serial_no:
				sl_entries = self.merge_similar_item_serial_nos(sl_entries)

			sl_entries.reverse()
			allow_negative_stock = cint(
				frappe.db.get_single_value("Stock Settings", "allow_negative_stock")
			)
			self.make_sl_entries(sl_entries, allow_negative_stock=allow_negative_stock)
