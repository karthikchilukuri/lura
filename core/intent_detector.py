from sentence_transformers import SentenceTransformer, util

class IntentDetector:

    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')

        self.intents = {
            "open_app": ["open youtube", "launch chrome", "start whatsapp"],
            "set_alarm": ["set alarm", "wake me at", "alarm for"],
            "create_reminder": ["remind me", "set reminder"],
            "search_web": ["search for", "google", "find on internet"],
            "send_message": ["send message", "text someone"]
        }

        self.intent_examples = []
        for intent, examples in self.intents.items():
            for example in examples:
                self.intent_examples.append((intent, example))

        self.example_embeddings = self.model.encode([ex for _, ex in self.intent_examples])

    def detect(self, text):

        input_embedding = self.model.encode(text)

        scores = util.cos_sim(input_embedding, self.example_embeddings)

        best_idx = scores.argmax()

        best_intent = self.intent_examples[best_idx][0]

        return best_intent