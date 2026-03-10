import spacy

class EntityExtractor:

    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")

    def extract(self, text):

        doc = self.nlp(text)

        entities = {}

        for ent in doc.ents:
            entities[ent.label_] = ent.text

        # Custom rule for app names
        words = text.lower().split()

        if "open" in words or "launch" in words:
            entities["APP"] = words[-1]

        return entities