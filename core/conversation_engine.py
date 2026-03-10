import random

class ConversationEngine:

    def reply(self, text):

        text = text.lower()

        if any(word in text for word in ["hi", "hello", "hey"]):
            responses = [
                "Hello! I'm AURA. How can I assist you?",
                "Hi there! What would you like to do today?",
                "Hey! I'm listening.",
                "Hello! How can I help you today?"
            ]
            return random.choice(responses)

        if "how are you" in text:
            responses = [
                "I'm functioning perfectly. Thanks for asking!",
                "All systems running smoothly.",
                "Doing great. Ready to help you."
            ]
            return random.choice(responses)

        return None