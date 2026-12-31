import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import now_datetime

DEFAULT_TASKS = {
    "Professional Amendment Letter": [
        "Verify employee record in HR system",
        "Confirm job title history",
        "Prepare Professional Amendment Letter",
    ],
    "Service Certificate": [
        "Verify employee record in HR system",
        "Confirm service start / end dates",
        "Prepare Service Certificate",
    ],
}

HR_ROLES = {"HR Officer", "HR Manager", "System Manager"}


class IrfanRequest(Document):
    def validate(self):
        self.set_applicant()
        self.enforce_state_rules()
        self.sync_task_timestamps()

    def set_applicant(self):
        if not self.applicant:
            self.applicant = frappe.session.user

    def enforce_state_rules(self):
        """Business rules tied to workflow transitions (BRD: Approve / Reject / Return)."""
        previous = self.get_doc_before_save()
        prev_state = previous.workflow_state if previous else None
        state = self.workflow_state

        if state == prev_state:
            return

        if state == "Submitted":
            self.submitted_on = now_datetime()
            if not self.tasks:
                self.create_default_tasks()

        if state in ("Rejected", "Returned to Applicant") and not (self.hr_remarks or "").strip():
            frappe.throw(_("HR Remarks are required when rejecting or returning a request."))

        if state in ("Approved", "Rejected", "Returned to Applicant"):
            self.reviewed_by = frappe.session.user
            self.reviewed_on = now_datetime()

        if state == "Completed":
            if not self.generated_document:
                frappe.throw(_("Attach the generated document before completing the request."))
            self.completed_on = now_datetime()
            for task in self.tasks:
                if task.status != "Done":
                    task.status = "Done"
                    task.completed_on = now_datetime()

    def create_default_tasks(self):
        for title in DEFAULT_TASKS.get(self.request_type, []):
            self.append("tasks", {"task_title": title, "status": "Open"})

    def sync_task_timestamps(self):
        for task in self.tasks:
            if task.status == "Done" and not task.completed_on:
                task.completed_on = now_datetime()
            elif task.status != "Done":
                task.completed_on = None


def _is_hr(user):
    return bool(HR_ROLES & set(frappe.get_roles(user)))


def get_permission_query_conditions(user=None):
    """List filter for portal users: only their own requests."""
    user = user or frappe.session.user
    if user == "Administrator" or _is_hr(user):
        return ""
    return f"(`tabIrfan Request`.`applicant` = {frappe.db.escape(user)})"


def has_permission(doc, ptype="read", user=None):
    user = user or frappe.session.user
    if user == "Administrator" or _is_hr(user):
        return True
    if doc.applicant != user:
        return False
    # Applicants may only edit while the request is theirs to act on.
    if ptype in ("write", "submit") and doc.workflow_state not in (None, "", "Draft", "Returned to Applicant"):
        return False
    return True
