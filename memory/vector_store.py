import faiss
import numpy as np

class VectorStore:

    def __init__(self):

        self.enabled = False
        self.texts = []

        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(
                "all-MiniLM-L6-v2",
                device="cpu"
            )
            self.dimension = 384
            self.index = faiss.IndexFlatL2(self.dimension)
            self.enabled = True
        except Exception as e:
            print("Vector memory disabled:", e)
            self.model = None
            self.index = None

    def add(self, text):

        if not self.enabled:
            return

        embedding = self.model.encode([text])
        self.index.add(np.array(embedding).astype("float32"))
        self.texts.append(text)

    def search(self, query, k=3):

        if not self.enabled or len(self.texts) == 0:
            return []

        query_embedding = self.model.encode([query])

        distances, indices = self.index.search(
            np.array(query_embedding).astype("float32"), k
        )

        results = []

        for i in indices[0]:
            if i < len(self.texts):
                results.append(self.texts[i])

        return results