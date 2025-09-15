# face_emotion.py
from deepface import DeepFace # pyright: ignore[reportMissingImports]
import cv2 # pyright: ignore[reportMissingImports]

def detect_emotion_from_face():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()

    if ret:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        return result[0]['dominant_emotion']
    else:
        return "neutral"
