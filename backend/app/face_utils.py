from pathlib import Path

import cv2
import numpy as np
from fastapi import HTTPException


BASE_DIR = Path(__file__).resolve().parent.parent
FACE_DIR = BASE_DIR / "registered_faces"

CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_detector = cv2.CascadeClassifier(CASCADE_PATH)


def detect_single_face(image_path: str):
    image = cv2.imread(image_path)

    if image is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid image file"
        )

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(
        gray_image,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(80, 80)
    )

    if len(faces) == 0:
        raise HTTPException(
            status_code=400,
            detail="No face detected in the uploaded image"
        )

    if len(faces) > 1:
        raise HTTPException(
            status_code=400,
            detail="Multiple faces detected. Please upload image with only one face"
        )

    x, y, w, h = faces[0]
    face_roi = gray_image[y:y + h, x:x + w]
    face_roi = cv2.resize(face_roi, (200, 200))

    return face_roi


def validate_uploaded_face(image_path: str):
    detect_single_face(image_path)
    return True


def train_face_recognizer(users):
    face_samples = []
    labels = []
    label_user_map = {}

    for user in users:
        image_path = Path(user.face_image_path)

        if not image_path.exists():
            continue

        try:
            face_roi = detect_single_face(str(image_path))
            face_samples.append(face_roi)
            labels.append(user.id)
            label_user_map[user.id] = user
        except HTTPException:
            continue

    if not face_samples:
        raise HTTPException(
            status_code=404,
            detail="No valid registered face images found"
        )

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(face_samples, np.array(labels))

    return recognizer, label_user_map


def recognize_face_from_image(uploaded_image_path: str, registered_users):
    test_face = detect_single_face(uploaded_image_path)

    recognizer, label_user_map = train_face_recognizer(registered_users)

    predicted_label, confidence_distance = recognizer.predict(test_face)

    confidence_threshold = 75

    if confidence_distance <= confidence_threshold and predicted_label in label_user_map:
        matched_user = label_user_map[predicted_label]
        confidence_score = round(max(0, 100 - confidence_distance), 2)

        return {
            "matched": True,
            "user": matched_user,
            "confidence": confidence_score
        }

    return {
        "matched": False,
        "user": None,
        "confidence": round(max(0, 100 - confidence_distance), 2)
    }