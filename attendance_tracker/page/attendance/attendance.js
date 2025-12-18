function markAttendance() {
    let employee = document.getElementById("employee").value;

    frappe.call({
        method: "attendance_tracker.api.mark_attendance",
        args: {
            employee: employee,
            status: "Present"
        },
        callback: function(r) {
            frappe.msgprint(r.message);
        }
    });
}
