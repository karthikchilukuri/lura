import random


class ResponseGenerator:

    def __init__(self):
        # phrases that should never appear in AURA's responses
        self.blocked_phrases = [
            "You are AURA",
            "system prompt",
            "As an AI language model",
            "You are an AI",
            "assistant created by",
            "instruction:"
        ]

    def clean_response(self, text):
        """
        Remove system prompt leakage or unwanted phrases
        """

        if text is None:
            return ""

        for phrase in self.blocked_phrases:
            text = text.replace(phrase, "")

        return text.strip()

    def generate(self, intent, entities):

        if intent == "greeting":

            responses = [
                "Hello! How can I assist you today?",
                "Hi there! What can I do for you?",
                "Hey! I'm AURA, ready to help.",
                "Hello! Tell me what you need.",
                "Hi! What would you like me to do?"
            ]

            response = random.choice(responses)
            return self.clean_response(response)

        if intent == "open_app":

            app = entities.get("APP", "that app")

            responses = [
                f"Opening {app} now.",
                f"Alright, launching {app}.",
                f"Got it, starting {app}.",
                f"{app} will open shortly."
            ]

            response = random.choice(responses)
            return self.clean_response(response)

        if intent == "set_alarm":

            time = entities.get("TIME", "the requested time")

            responses = [
                f"Alarm scheduled for {time}.",
                f"Your alarm is set for {time}.",
                f"I've scheduled the alarm for {time}.",
                f"Done. Alarm will ring at {time}."
            ]

            response = random.choice(responses)
            return self.clean_response(response)

        # fallback response
        response = "I'm still learning. Could you rephrase that?"

        return self.clean_response(response)