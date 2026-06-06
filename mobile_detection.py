import os
from datetime import datetime
from ultralytics import YOLO
import cv2
import pyttsx3

# Voice engine
engine = pyttsx3.init()

def speak_alert():
    engine.say("Warning. Mobile phone detected.")
    engine.runAndWait()

# Load YOLO model
model = YOLO("yolov8n.pt")

# Create violations folder
os.makedirs("violations", exist_ok=True)

cap = cv2.VideoCapture(0)

last_capture = ""
alert_given = False

while True:

    ret, frame = cap.read()

    if not ret:
        break

    phone_found = False

    results = model(frame)

    for result in results:

        boxes = result.boxes

        for box in boxes:

            cls = int(box.cls[0])
            class_name = model.names[cls]

            if class_name == "cell phone":

                phone_found = True

                # Voice alert only once
                if not alert_given:
                    print("PHONE DETECTED")
                    speak_alert()
                    alert_given = True

                # Get box coordinates
                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                # Save screenshot
                current_time = datetime.now().strftime("%Y%m%d_%H%M%S")

                if current_time != last_capture:

                    filename = (
                        f"violations/phone_{current_time}.jpg"
                    )

                    cv2.imwrite(
                        filename,
                        frame
                    )

                    print(
                        "Screenshot Saved:",
                        filename
                    )

                    last_capture = current_time

                # Draw rectangle
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    "Mobile Phone Detected!",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

    # Reset alert when phone disappears
    if not phone_found:
        alert_given = False

    cv2.imshow(
        "Mobile Phone Detection",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()