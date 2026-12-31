app_name = "irfan_service"
app_title = "Irfan Service"
app_publisher = "Yaseer Digital Services Platform"
app_description = (
    "Irfan Service - Professional Amendment Letter / Service Certificate requests "
    "for former employees (retired or resigned)."
)
app_email = "it@example.com"
app_license = "MIT"
required_apps = []

# Records exported as JSON under irfan_service/fixtures/ and re-created on
# every `bench migrate`. Roles, workflow, notifications and portal menu all
# come from files, so the install is fully repeatable.
fixtures = [
    {"dt": "Role", "filters": [["name", "in", ["Irfan Applicant", "HR Officer", "HR Manager"]]]},
    {"dt": "Workflow State", "filters": [["name", "in", [
        "Draft", "Submitted", "Under HR Review", "Returned to Applicant",
        "Approved", "Rejected", "Completed",
    ]]]},
    {"dt": "Workflow Action Master", "filters": [["name", "in", [
        "Submit", "Start Review", "Approve", "Reject", "Return", "Resubmit", "Complete",
    ]]]},
    {"dt": "Workflow", "filters": [["name", "=", "Irfan Request Workflow"]]},
    {"dt": "Notification", "filters": [["name", "like", "Irfan%"]]},
    {"dt": "Portal Menu Item", "filters": [["route", "=", "/irfan-request"]]},
]

# Anyone who signs up on the website gets this role, so a former employee
# can submit an Irfan request immediately.
website_user_roles = ["Irfan Applicant"]

role_home_page = {
    "Irfan Applicant": "irfan-request",
    "HR Officer": "app/irfan-request",
    "HR Manager": "app/irfan-service",
}

# Creates roles + demo users right after `bench install-app irfan_service`.
after_install = "irfan_service.setup.install.after_install"

# Portal users only ever see their own requests.
permission_query_conditions = {
    "Irfan Request": "irfan_service.irfan_service.doctype.irfan_request.irfan_request.get_permission_query_conditions",
}
has_permission = {
    "Irfan Request": "irfan_service.irfan_service.doctype.irfan_request.irfan_request.has_permission",
}
