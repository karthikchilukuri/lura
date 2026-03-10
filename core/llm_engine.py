import requests

class LLMEngine:

    def __init__(self, model="qwen2:1.5b"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def generate(self, prompt):

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.6,
                "num_predict": 150
            }
        }

        response = requests.post(self.url, json=payload)

        return response.json()["response"]