import cv2
import os
import numpy as np

dataset_path = "dataset"

faces = []
labels = []

label_map = {
    "Alfiya": 0
}

for person_name in os.listdir(dataset_path):

    person_folder = os.path.join(
        dataset_path,
        person_name
    )

    label = label_map[person_name]

    for image_name in os.listdir(person_folder):

        image_path = os.path.join(
            person_folder,
            image_name
        )

        img = cv2.imread(
            image_path,
            cv2.IMREAD_GRAYSCALE
        )

        faces.append(img)
        labels.append(label)

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.train(
    faces,
    np.array(labels)
)

recognizer.save("trainer.yml")

print("Model Trained Successfully")