import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

print("🤖 Groq Chatbot Started! Type 'quit' to exit.\n")

messages = []

while True:
    user_input = input("You: ")
    
    if user_input.lower() == 'quit':
        print("Goodbye! 👋")
        break
    
    messages.append({
        "role": "user",
        "content": user_input
    })
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
    )
    
    assistant_message = response.choices[0].message.content
    
    messages.append({
        "role": "assistant", 
        "content": assistant_message
    })
    
    print(f"\n🤖 Bot: {assistant_message}\n")