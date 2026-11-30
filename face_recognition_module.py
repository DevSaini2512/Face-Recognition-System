import face_recognition
import cv2
import numpy as np
import os
from datetime import datetime


# ===============================
# LOAD STUDENTS
# ===============================
def load_known_faces():
    known_encodings = []
    known_names = []

    if not os.path.exists("students"):
        os.makedirs("students")

    for file in os.listdir("students"):
        if file.endswith(".jpg") or file.endswith(".png"):
            path = os.path.join("students", file)
            image = face_recognition.load_image_file(path)
            encodings = face_recognition.face_encodings(image)

            if len(encodings) > 0:
                known_encodings.append(encodings[0])
                known_names.append(os.path.splitext(file)[0])

    return known_encodings, known_names


# ===============================
# MARK ATTENDANCE
# ===============================
def mark_attendance(name):
    if not os.path.exists("attendance.csv"):
        with open("attendance.csv", "w") as f:
            f.write("Name,Date,Time\n")

    with open("attendance.csv", "r+") as f:
        data = f.readlines()
        names = [line.split(",")[0] for line in data]

        if name not in names:
            now = datetime.now()
            f.write(f"{name},{now.date()},{now.strftime('%H:%M:%S')}\n")


# ===============================
# CAPTURE STUDENT
# ===============================
def capture_student(name):
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Capture", frame)

        key = cv2.waitKey(1)

        if key == ord('s'):
            cv2.imwrite(f"students/{name}.jpg", frame)
            break

        if key == ord('q'):
            break

        try:
            if cv2.getWindowProperty("Capture", 0) < 0:
                break
        except:
            break

    cap.release()
    cv2.destroyAllWindows()
    cv2.waitKey(1)


# ===============================
# START RECOGNITION
# ===============================
def start_recognition():
    known_encodings, known_names = load_known_faces()

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Camera not accessible")
        return

    while True:
        ret, frame = cap.read()

        # ✅ IMPORTANT FIX
        if not ret or frame is None:
            break

        small = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

        faces = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, faces)

        for (top, right, bottom, left), face_encoding in zip(faces, encodings):

            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            matches = face_recognition.compare_faces(known_encodings, face_encoding)
            face_dist = face_recognition.face_distance(known_encodings, face_encoding)

            name = "Unknown"

            if len(face_dist) > 0:
                best = np.argmin(face_dist)
                if matches[best]:
                    name = known_names[best]
                    mark_attendance(name)

            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)

            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.putText(frame, name, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        cv2.imshow("Face Attendance", frame)

        # Exit on Q
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        # Exit on window close
        try:
            if cv2.getWindowProperty("Face Attendance", 0) < 0:
                break
        except:
            break

    cap.release()
    cv2.destroyAllWindows()
    cv2.waitKey(1)