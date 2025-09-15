# chatbot.py

def generate_response(user_input, emotion):
    responses = {
        "joy": "I'm glad you're feeling happy! 😊 What made your day so good?",
        "sadness": "I'm sorry to hear that. Want to talk about it?",
        "anger": "That sounds frustrating. Want to vent more?",
        "fear": "It's okay to feel afraid. I'm here with you.",
        "love": "That's wonderful! Love makes life beautiful.",
        "surprise": "Oh wow! That’s unexpected. Tell me more!"
    }

    return responses.get(emotion.lower(), "I'm here to talk if you need me.")
