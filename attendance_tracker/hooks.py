app_name = "attendance_tracker"
app_title = "Attendance Tracker"
app_publisher = "Abdul Feroz"
app_description = "Simple Attendance Management System"
app_email = "jjjferoz.12@gmail.com"
app_license = "MIT"

doc_events = {
    "Attendance": {
        "after_insert": "attendance_tracker.api.after_attendance_insert"
    }
}
