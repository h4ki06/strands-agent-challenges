"""
Challenge 4: The Full Agent — Tools + Memory + Streaming
Combine everything into one powerful agent.
Model: Amazon Nova Pro via Bedrock
"""

import os
os.environ["BYPASS_TOOL_CONSENT"] = "true"

from datetime import date, datetime

from strands import Agent, tool
from strands_tools import calculator

MODEL = "us.amazon.nova-pro-v1:0"


# ============================================================
# Streaming callback
# ============================================================

def stream_callback(**kwargs):
    if "data" in kwargs:
        print(kwargs["data"], end="", flush=True)

    elif (
        "current_tool_use" in kwargs
        and kwargs["current_tool_use"]
        and kwargs["current_tool_use"].get("name")
    ):
        print(
            f"\n🔧 Using tool: {kwargs['current_tool_use']['name']}\n"
        )


# ============================================================
# Custom Weather Tool
# ============================================================

@tool
def weather(city: str) -> str:
    """
    Get weather information for a city.
    """
    return f"The weather in {city} is sunny and 30°C."


# ============================================================
# Custom Age Calculator Tool
# ============================================================

@tool
def age_calculator(birth_date: str) -> str:
    """
    Calculate age from birth date.
    Format: YYYY-MM-DD
    """
    born = datetime.strptime(birth_date, "%Y-%m-%d").date()
    today = date.today()

    age = (
        today.year
        - born.year
        - ((today.month, today.day) < (born.month, born.day))
    )

    return f"The person is {age} years old."


# ============================================================
# Simple Memory
# ============================================================

memory = {}


# ============================================================
# Full Agent
# ============================================================

agent = Agent(
    model=MODEL,
    tools=[
        calculator,
        weather,
        age_calculator
    ],
    callback_handler=stream_callback,
    system_prompt="""
You are a helpful assistant.

Use tools whenever needed.

You can:
- Calculate math
- Check weather
- Calculate age

Answer clearly and concisely.
"""
)


# ============================================================
# Chat Loop
# ============================================================

print("🤖 Full Agent Ready! Type 'quit' to exit.")
print("Try: 'What's the weather in Delhi and how old is someone born 2000-01-01?'")
print("Try: 'Remember my name is Harkirat' then 'What's my name?'\n")

while True:

    try:

        user_input = input("You: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "q"):
            print("Bye! 👋")
            break

        # --------------------------------------------
        # Memory Save
        # --------------------------------------------

        if "remember my name is" in user_input.lower():

            name = user_input.split("is", 1)[1].strip()

            memory["name"] = name

            print(f"\nAgent: Got it. I'll remember that your name is {name}.\n")

            continue

        # --------------------------------------------
        # Memory Recall
        # --------------------------------------------

        if (
            "what's my name" in user_input.lower()
            or "what is my name" in user_input.lower()
        ):

            if "name" in memory:
                print(f"\nAgent: Your name is {memory['name']}.\n")
            else:
                print("\nAgent: I don't know your name yet.\n")

            continue

        # --------------------------------------------
        # Normal Agent
        # --------------------------------------------

        print("\nAgent: ", end="")

        response = agent(user_input)

        if response:
            print(response)

        print()

    except KeyboardInterrupt:

        print("\nBye! 👋")
        break

    except Exception as e:

        print(f"\n❌ Error: {e}")


print("\n✅ Challenge 4 complete! 🏆")