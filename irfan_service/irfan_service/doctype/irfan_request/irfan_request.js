frappe.ui.form.on("Irfan Request", {
    refresh(frm) {
        if (frm.doc.workflow_state) {
            const colors = {
                "Draft": "gray", "Submitted": "blue", "Under HR Review": "orange",
                "Returned to Applicant": "yellow", "Approved": "green",
                "Rejected": "red", "Completed": "green",
            };
            frm.page.set_indicator(__(frm.doc.workflow_state), colors[frm.doc.workflow_state] || "gray");
        }
        if (frm.doc.generated_document) {
            frm.add_custom_button(__("Download Document"), () => window.open(frm.doc.generated_document));
        }
    },
});
