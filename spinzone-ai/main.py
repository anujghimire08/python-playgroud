from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

MODEL = "gemini-3.8-flash"

instructions = """
You are a helpful assistant.
Remember information from the current conversation.
Answer questions using the conversation history.
"""

history = [
    {
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "My favorite sport is bgmi."
            }
        ]
    }
]

# FIRST REQUEST
turn1 = client.interactions.create(
    model=MODEL,
    system_instruction=instructions,
    input=history,
    store=False
)

print("First response:")
print(turn1.output_text)

# Add Gemini's generated steps to our existing history
history.extend(
    turn1.steps
)

# Add the customer's next message
history.append({
    "type": "user_input",
    "content": [
        {
            "type": "text",
            "text": "What is my favorite sport?"
        }
    ]
})

# SECOND REQUEST
turn2 = client.interactions.create(
    model=MODEL,
    system_instruction=instructions,
    input=history,
    store=False
)

print("\nSecond response:")
print(turn2.output_text)

client.close()