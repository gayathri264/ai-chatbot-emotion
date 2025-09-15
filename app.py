# app.py
import streamlit as st # pyright: ignore[reportMissingImports]
from emotion_detector import detect_emotion
from chatbot import generate_response

st.title("Real-Time Emotion-Aware Chatbot")

user_input = st.text_input("You:", "")

if user_input:
    emotion, score = detect_emotion(user_input)
    response = generate_response(user_input, emotion)
    
    st.write(f"**Detected Emotion:** {emotion} ({round(score, 2)})")
    st.write(f"**Chatbot:** {response}")
