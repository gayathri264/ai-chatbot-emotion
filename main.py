# main.py
from emotion_detector import detect_emotion
from chatbot import generate_response
# from face_emotion import detect_emotion_from_face  # Optional

def chat():
    print("Chatbot: Hi! I'm your emotional support bot. How are you today?")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Chatbot: Take care! Bye. 👋")
            break

        emotion, score = detect_emotion(user_input)
        print(f"[Detected Emotion: {emotion} ({round(score, 2)})]")
        
        # emotion = detect_emotion_from_face()  # Optional
        response = generate_response(user_input, emotion)
        print("Chatbot:", response)

if __name__ == "__main__":
    chat()
