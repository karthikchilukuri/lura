from memory.short_term_memory import ShortTermMemory
from memory.long_term_memory import LongTermMemory
from memory.vector_store import VectorStore


class MemoryManager:

    def __init__(self):

        self.short = ShortTermMemory()
        self.long = LongTermMemory()

        try:
            self.vector = VectorStore()
        except:
            self.vector = None

    def remember(self, role, message):

        entry = f"{role}: {message}"

        self.short.add(role, message)

        if self.vector:
            self.vector.add(entry)

    def save_fact(self, key, value):

        self.long.save(key, value)

    def recall(self, key):

        return self.long.load(key)

    def retrieve_related(self, query):

        if self.vector:
            return self.vector.search(query)

        return []

    def get_context(self):

        return self.short.get_history()