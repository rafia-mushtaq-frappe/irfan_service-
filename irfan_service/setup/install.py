import frappe
from frappe.utils.fixtures import sync_fixtures

ROLES = {
    "Irfan Applicant": {"desk_access": 0},
    "HR Officer": {"desk_access": 1},
    "HR Manager": {"desk_access": 1},
}

# Demo accounts for the GM presentation. Password for all: Irfan@123
DEMO_USERS = [
    {
        "email": "applicant@demo.local", "first_name": "Ahmed", "last_name": "Al-Rashid",
        "roles": ["Irfan Applicant"], "user_type": "Website User",
        "mobile_no": "0501234567", "national_id": "1012345678",
    },
    {
        "email": "hr.officer@demo.local", "first_name": "Sara", "last_name": "Al-Otaibi",
        "roles": ["HR Officer"], "user_type": "System User",
    },
    {
        "email": "hr.manager@demo.local", "first_name": "Khalid", "last_name": "Al-Harbi",
        "roles": ["HR Manager", "HR Officer"], "user_type": "System User",
    },
]
DEMO_PASSWORD = "Irfan@123"


def after_install():
    create_roles()
    create_national_id_field()
    set_portal_default_role()
    add_portal_menu_item()
    # after_install runs *before* Frappe syncs fixtures, so sync now to make
    # the workflow and notifications available for the demo users below.
    sync_fixtures("irfan_service")
    create_demo_users()
    frappe.db.commit()


def create_roles():
    for name, props in ROLES.items():
        if not frappe.db.exists("Role", name):
            frappe.get_doc({"doctype": "Role", "role_name": name, **props}).insert(ignore_permissions=True)


def set_portal_default_role():
    """Anyone who signs up on the website becomes an Irfan Applicant."""
    frappe.db.set_single_value("Portal Settings", "default_role", "Irfan Applicant")


def add_portal_menu_item():
    """Adds 'Irfan Requests' to the portal sidebar for applicants."""
    portal = frappe.get_doc("Portal Settings")
    if any(i.route == "/irfan-request" for i in portal.menu):
        return
    portal.append("menu", {
        "title": "Irfan Requests",
        "route": "/irfan-request",
        "reference_doctype": "Irfan Request",
        "role": "Irfan Applicant",
        "enabled": 1,
    })
    portal.save(ignore_permissions=True)


def create_national_id_field():
    """Custom field on User so the ID Number can be fetched into the request."""
    if frappe.db.exists("Custom Field", {"dt": "User", "fieldname": "national_id"}):
        return
    frappe.get_doc({
        "doctype": "Custom Field",
        "dt": "User",
        "fieldname": "national_id",
        "label": "National ID",
        "fieldtype": "Data",
        "insert_after": "mobile_no",
    }).insert(ignore_permissions=True)


def create_demo_users():
    for u in DEMO_USERS:
        if frappe.db.exists("User", u["email"]):
            continue
        user = frappe.get_doc({
            "doctype": "User",
            "email": u["email"],
            "first_name": u["first_name"],
            "last_name": u["last_name"],
            "user_type": u["user_type"],
            "mobile_no": u.get("mobile_no"),
            "national_id": u.get("national_id"),
            "send_welcome_email": 0,
            "new_password": DEMO_PASSWORD,
            "roles": [{"role": r} for r in u["roles"]],
        })
        user.flags.ignore_permissions = True
        user.insert()
