from attendance import mark_attendance
import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")

name_map = {
    0: "Alfiya"
}

cap = cv2.VideoCapture(0)

attendance_done = set()
while True:

    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(100, 100)
    )

    for (x, y, w, h) in faces:

        face_roi = gray[y:y+h, x:x+w]

        # Resize to fixed size
        face_roi = cv2.resize(face_roi, (200, 200))

        try:
            label, confidence = recognizer.predict(face_roi)

            print("Label:", label, "Confidence:", confidence)

            if confidence < 100:
                name = name_map.get(label, "Unknown")
                if name not in attendance_done:
                      print("Recognized:", name)
                      mark_attendance(name)
                      attendance_done.add(name)
                color = (0, 255, 0)
            else:
                name = "Unknown"
                color = (0, 0, 255)

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                color,
                2
            )

            cv2.putText(
                frame,
                f"{name}",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

        except Exception as e:
            print(e)

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
