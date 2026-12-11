
import cv2
import csv
import time
import os

camera = cv2.VideoCapture(0)

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

start_time = None
attendance_marked = False
required_time = 5  # Seconds

while True:
    success, frame = camera.read()

    if not success:
        print("Cannot access webcam")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray, 1.1, 5, minSize=(30, 30)
    )

    if len(faces) > 0:
        if start_time is None:
            start_time = time.time()

        elapsed = time.time() - start_time

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        if elapsed >= required_time and not attendance_marked:
            file_exists = os.path.exists("attendance.csv")

            with open("attendance.csv", "a", newline="") as file:
                writer = csv.writer(file)

                if not file_exists:
                    writer.writerow(["Student", "Date", "Time", "Status"])

                writer.writerow([
                    "Student 1",
                    time.strftime("%Y-%m-%d"),
                    time.strftime("%H:%M:%S"),
                    "Present"
                ])

            attendance_marked = True
            print("Attendance marked successfully!")

        cv2.putText(frame, f"Presence: {int(elapsed)} seconds",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0, 255, 0), 2)

    else:
        start_time = None
        cv2.putText(frame, "No face detected",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0, 0, 255), 2)

    cv2.imshow("Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()