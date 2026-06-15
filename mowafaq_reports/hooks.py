app_name = "mowafaq_reports"
app_title = "Mowafaq Reports"
app_publisher = "Mowafaq Reports"
app_description = "Mowafaq Reports "
app_email = "anzar.ahmad@ajialtech.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "mowafaq_reports",
# 		"logo": "/assets/mowafaq_reports/logo.png",
# 		"title": "Mowafaq Reports",
# 		"route": "/mowafaq_reports",
# 		"has_permission": "mowafaq_reports.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/mowafaq_reports/css/mowafaq_reports.css"
# app_include_js = "/assets/mowafaq_reports/js/mowafaq_reports.js"

# include js, css files in header of web template
# web_include_css = "/assets/mowafaq_reports/css/mowafaq_reports.css"
# web_include_js = "/assets/mowafaq_reports/js/mowafaq_reports.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "mowafaq_reports/public/scss/website"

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
# app_include_icons = "mowafaq_reports/public/icons.svg"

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

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "mowafaq_reports.utils.jinja_methods",
# 	"filters": "mowafaq_reports.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "mowafaq_reports.install.before_install"
# after_install = "mowafaq_reports.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "mowafaq_reports.uninstall.before_uninstall"
# after_uninstall = "mowafaq_reports.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "mowafaq_reports.utils.before_app_install"
# after_app_install = "mowafaq_reports.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "mowafaq_reports.utils.before_app_uninstall"
# after_app_uninstall = "mowafaq_reports.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "mowafaq_reports.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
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
#     "daily": [
#         "mowafaq_reports.api.daily_activity_email.send_daily_activity_email"
#     ]
# }
scheduler_events = {
    "cron": {
        "55 23 * * *": [
            "mowafaq_reports.mowafaq_reports.api.daily_activity_email.send_daily_activity_email"
        ]
    }
}
# scheduler_events = {
#     "cron": {
#         "15 20 * * *": [
#             "mowafaq_reports.mowafaq_reports.api.daily_activity_email.send_daily_activity_email"
#         ]
#     }
# }

# scheduler_events = {
# 	"all": [
# 		"mowafaq_reports.tasks.all"
# 	],
# 	"daily": [
# 		"mowafaq_reports.tasks.daily"
# 	],
# 	"hourly": [
# 		"mowafaq_reports.tasks.hourly"
# 	],
# 	"weekly": [
# 		"mowafaq_reports.tasks.weekly"
# 	],
# 	"monthly": [
# 		"mowafaq_reports.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "mowafaq_reports.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "mowafaq_reports.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "mowafaq_reports.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["mowafaq_reports.utils.before_request"]
# after_request = ["mowafaq_reports.utils.after_request"]

# Job Events
# ----------
# before_job = ["mowafaq_reports.utils.before_job"]
# after_job = ["mowafaq_reports.utils.after_job"]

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
# 	"mowafaq_reports.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

