app_name = "unchanged_sr_rows_patch"
app_title = "Unchanged Stock Reconciliation Rows Patch"
app_publisher = "Tallis-Larsen"
app_description = "Adds a toggle to allow unchanged Stock Reconciliation rows to be saved."
app_email = "tallisblarsen@gmail.com"
app_license = "agpl-3.0"

fixtures = [
	{
		"dt": "Custom Field",
		"filters": [
			["dt", "=", "Stock Settings"],
			["fieldname", "in", ["column_break_sr_patch", "remove_unchanged_stock_reconciliation_entries"]],
		],
	}
]

extend_doctype_class = {
	"Stock Reconciliation": "unchanged_sr_rows_patch.overrides.stock_reconciliation.StockReconciliationPatch"
}


# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "unchanged_sr_rows_patch",
# 		"logo": "/assets/unchanged_sr_rows_patch/logo.png",
# 		"title": "Unchanged Stock Reconciliation Rows Patch",
# 		"route": "/unchanged_sr_rows_patch",
# 		"has_permission": "unchanged_sr_rows_patch.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/unchanged_sr_rows_patch/css/unchanged_sr_rows_patch.css"
# app_include_js = "/assets/unchanged_sr_rows_patch/js/unchanged_sr_rows_patch.js"

# include js, css files in header of web template
# web_include_css = "/assets/unchanged_sr_rows_patch/css/unchanged_sr_rows_patch.css"
# web_include_js = "/assets/unchanged_sr_rows_patch/js/unchanged_sr_rows_patch.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "unchanged_sr_rows_patch/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "unchanged_sr_rows_patch/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "unchanged_sr_rows_patch.utils.jinja_methods",
# 	"filters": "unchanged_sr_rows_patch.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "unchanged_sr_rows_patch.install.before_install"
# after_install = "unchanged_sr_rows_patch.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "unchanged_sr_rows_patch.uninstall.before_uninstall"
# after_uninstall = "unchanged_sr_rows_patch.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "unchanged_sr_rows_patch.utils.before_app_install"
# after_app_install = "unchanged_sr_rows_patch.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "unchanged_sr_rows_patch.utils.before_app_uninstall"
# after_app_uninstall = "unchanged_sr_rows_patch.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "unchanged_sr_rows_patch.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "unchanged_sr_rows_patch.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"unchanged_sr_rows_patch.tasks.all"
# 	],
# 	"daily": [
# 		"unchanged_sr_rows_patch.tasks.daily"
# 	],
# 	"hourly": [
# 		"unchanged_sr_rows_patch.tasks.hourly"
# 	],
# 	"weekly": [
# 		"unchanged_sr_rows_patch.tasks.weekly"
# 	],
# 	"monthly": [
# 		"unchanged_sr_rows_patch.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "unchanged_sr_rows_patch.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "unchanged_sr_rows_patch.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "unchanged_sr_rows_patch.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "unchanged_sr_rows_patch.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["unchanged_sr_rows_patch.utils.before_request"]
# after_request = ["unchanged_sr_rows_patch.utils.after_request"]

# Job Events
# ----------
# before_job = ["unchanged_sr_rows_patch.utils.before_job"]
# after_job = ["unchanged_sr_rows_patch.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"unchanged_sr_rows_patch.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

