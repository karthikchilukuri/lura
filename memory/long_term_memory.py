import json
import os

class LongTermMemory:

    def __init__(self, file_path="memory/user_memory.json"):
        self.file_path = file_path

        if not os.path.exists(file_path):
            with open(file_path, "w") as f:
                json.dump({}, f)

    def save(self, key, value):

        with open(self.file_path, "r") as f:
            data = json.load(f)

        data[key] = value

        with open(self.file_path, "w") as f:
            json.dump(data, f)

    def load(self, key):

        with open(self.file_path, "r") as f:
            data = json.load(f)

        return data.get(key)