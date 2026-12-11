
import os
import csv
import pandas as pd

print("\n--- STUDENT ANALYTICS ---")

if os.path.exists("attendance.csv"):

    data = pd.read_csv("attendance.csv")

    if not data.empty:
        print("\nAttendance Records:")
        print(data)

        total_records = len(data)
        present_count = len(data[data["Status"] == "Present"])

        attendance_percentage = (
            present_count / total_records
        ) * 100

        print("\nTotal Attendance Records:", total_records)
        print("Present Records:", present_count)
        print("Attendance Percentage:", round(attendance_percentage, 2), "%")

    else:
        print("No attendance records found.")

else:
    print("Attendance file does not exist.")

print("\nStudent Analytics Completed!")
