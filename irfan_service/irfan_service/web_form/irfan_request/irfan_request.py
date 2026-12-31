import frappe


def get_context(context):
    # Pre-fill the read-only applicant fields from the logged-in user's account.
    if frappe.session.user != "Guest":
        user = frappe.get_cached_doc("User", frappe.session.user)
        context.applicant_defaults = {
            "full_name": user.full_name,
            "national_id": user.get("national_id"),
            "mobile_number": user.mobile_no,
            "email_address": user.email,
        }
