# emotion_detector.py
from transformers import pipeline # pyright: ignore[reportMissingImports]

emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", return_all_scores=False)

def detect_emotion(text):
    result = emotion_classifier(text)[0]
    return result['label'], result['score']
