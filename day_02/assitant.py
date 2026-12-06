from dotenv import load_dotenv
import groq
import os

load_dotenv()

client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("=" * 40)
print("          MY AI ASSISTANT (GROQ)        ")
print("=" * 40)

while True:
    query = input("Hello! I am you GenAI Agent. Ask me Question Please: ")

    if query=="exit" or query=="quit":
        print("AI: Goodbye! Have a great day!")
        break 
    
    messages.append({"role": "user", "content": query})

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=messages
    )
    ai_message = response.choices[0].message.content
    messages.append({"role": "assistant", "content": ai_message})
    print(f"GenAI: {ai_message} ")

