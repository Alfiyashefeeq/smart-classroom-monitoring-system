import cv2
import os

faceCascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    'haarcascade_frontalface_default.xml'
)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

count = 0

path = "dataset/Alfiya"

while True:

    success, img = cap.read()

    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )

    faces = faceCascade.detectMultiScale(
        gray,
        1.1,
        4
    )

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]

        file_name = os.path.join(
            path,
            f"{count}.jpg"
        )

        cv2.imwrite(file_name, face)

        count += 1

        cv2.rectangle(
            img,
            (x, y),
            (x+w, y+h),
            (255, 0, 0),
            2
        )

    cv2.imshow(
        "Capturing Faces",
        img
    )

    if cv2.waitKey(1) == 27 or count >= 50:
        break

cap.release()
cv2.destroyAllWindows()