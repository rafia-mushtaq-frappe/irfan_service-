frappe.ready(function () {
    const defaults = {{ applicant_defaults | tojson }};
    const is_new = !frappe.web_form.doc.name;

    if (is_new) {
        Object.entries(defaults).forEach(([k, v]) => v && frappe.web_form.set_value(k, v));
        // Status / HR / Tasks sections are meaningless before submission.
        ["section_status", "section_tasks"].forEach(f => frappe.web_form.set_df_property(f, "hidden", 1));
        frappe.web_form.set_df_property("workflow_state", "hidden", 1);
        frappe.web_form.set_df_property("submitted_on", "hidden", 1);
        frappe.web_form.set_df_property("hr_remarks", "hidden", 1);
        frappe.web_form.set_df_property("generated_document", "hidden", 1);
        frappe.web_form.set_df_property("tasks", "hidden", 1);
        return;
    }

    const state = frappe.web_form.doc.workflow_state;
    const editable = state === "Draft" || state === "Returned to Applicant";

    // Once submitted, the applicant can only read; HR owns the document.
    if (!editable) {
        ["request_type", "employee_id", "last_position", "service_end_reason"]
            .forEach(f => frappe.web_form.set_df_property(f, "read_only", 1));
        $(".web-form-actions .btn-primary").hide();
    }

    if (!frappe.web_form.doc.hr_remarks) {
        frappe.web_form.set_df_property("hr_remarks", "hidden", 1);
    }
    if (!frappe.web_form.doc.generated_document) {
        frappe.web_form.set_df_property("generated_document", "hidden", 1);
    }

    // "Submit" / "Resubmit" moves the request into the HR workflow.
    if (editable) {
        const label = state === "Returned to Applicant" ? __("Resubmit Request") : __("Submit Request");
        const action = state === "Returned to Applicant" ? "Resubmit" : "Submit";
        const $btn = $(`<button class="btn btn-success btn-sm ml-2">${label}</button>`);
        $(".web-form-actions").append($btn);
        $btn.on("click", () => {
            frappe.web_form.save().then(() => {
                frappe.call({
                    method: "frappe.model.workflow.apply_workflow",
                    args: { doc: frappe.web_form.doc, action: action },
                    callback: () => {
                        frappe.msgprint(__("Your request has been submitted to Human Resources."));
                        setTimeout(() => (window.location.href = "/irfan-request"), 1500);
                    },
                });
            });
        });
    }
});
