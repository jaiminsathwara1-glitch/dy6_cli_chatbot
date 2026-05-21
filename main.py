from groq import Groq

import os

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY", "your-api-key-here")
)

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": "Hello from Python",
        }
    ],
    model="llama-3.3-70b-versatile",
)

print(chat_completion.choices[0].message.content)