import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    return {}

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f)

memory = load_memory()

print("🧠 Memory Agent Ready!")
print("Try: 'Remember that my name is Harkirat and I love biryani'")
print("Then: 'What's my name and what food do I like?'")
print("Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ("quit", "exit", "q"):
        print("Bye! 👋")
        break

    if "my name is" in user_input.lower() and "i love" in user_input.lower():
        name_part = user_input.split("my name is", 1)[1].split("and", 1)[0].strip()
        food_part = user_input.split("I love", 1)[1].strip()

        memory["name"] = name_part
        memory["food"] = food_part
        save_memory(memory)

        print(f"Agent: Got it. Your name is {name_part} and you love {food_part}.")

    elif "what's my name" in user_input.lower() or "what is my name" in user_input.lower():
        print(f"Agent: Your name is {memory.get('name')} and you like {memory.get('food')}.")

    else:
        print("Agent: I can remember your name and favorite food.")

print("\n✅ Challenge 3 complete!")