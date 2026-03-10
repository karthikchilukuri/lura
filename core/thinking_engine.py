import ollama


class ThinkingEngine:

    def __init__(self):

        self.model = "phi3:mini"

    def think(self, user_input, memory_context="", related_memories=None):

        if not user_input or user_input.strip() == "":
            return "I didn't hear anything. Could you repeat?"

        memory_text = ""

        if related_memories:
            memory_text = "\n".join(related_memories)

        response = ollama.chat(
            model=self.model,
            options={
                "num_predict": 60,
                "num_thread": 8,
                "temperature": 0.6
            },
            messages=[
                {
                    "role": "system",
                    "content": f"""
You are AURA, an intelligent AI assistant created by Karthikeya.

Your name is strictly AURA.

Known user facts:
{memory_context}

Relevant past conversation:
{memory_text}

Answer briefly and clearly.
"""
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        )

        return response["message"]["content"]