from core.thinking_engine import ThinkingEngine
from memory.memory_manager import MemoryManager
from voice.voice_pipeline import get_voice_input, speak_output

thinker = ThinkingEngine()
memory = MemoryManager()

print("AURA Voice Assistant Started")
print("-----------------------------")

while True:

    user_input = get_voice_input()

    if not user_input or user_input.strip() == "":
        continue

    print("You:", user_input)

    memory.remember("user", user_input)

    related_memories = memory.retrieve_related(user_input)

    reply = thinker.think(user_input, "", related_memories)

    memory.remember("assistant", reply)

    print("AURA:", reply)

    speak_output(reply)