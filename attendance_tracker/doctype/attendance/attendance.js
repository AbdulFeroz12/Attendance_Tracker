frappe.ui.form.on('Attendance', {
    refresh(frm) {
        frm.add_custom_button('Mark Present', () => {
            frm.set_value('status', 'Present');
        });
    }
});
