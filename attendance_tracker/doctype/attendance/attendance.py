import frappe
from frappe.model.document import Document

class Attendance(Document):
    def before_save(self):
        if self.in_time and self.out_time:
            if self.out_time <= self.in_time:
                frappe.throw("Out Time must be greater than In Time")
