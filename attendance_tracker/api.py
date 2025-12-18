import frappe

@frappe.whitelist()
def mark_attendance(employee, status):
    doc = frappe.get_doc({
        "doctype": "Attendance",
        "employee": employee,
        "attendance_date": frappe.utils.today(),
        "status": status
    })
    doc.insert()
    return "Attendance marked successfully"

def after_attendance_insert(doc, method):
    frappe.msgprint(f"Attendance marked for {doc.employee}")
