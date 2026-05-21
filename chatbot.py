from groq import Groq
import os

# Set your API key
client = Groq(
    api_key=os.environ.get("GROQ_API_KEY", "your-api-key-here")
)

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

print("Groq CLI Chatbot")
print("Type 'exit' to quit.\n")

while True:
    # User input
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chat ended.")
        break

    # Save user message
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send request to Groq
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    # Extract AI reply
    ai_reply = response.choices[0].message.content

    # Print reply
    print(f"AI: {ai_reply}\n")

    # Save AI response to history
    messages.append({
        "role": "assistant",
        "content": ai_reply
    })