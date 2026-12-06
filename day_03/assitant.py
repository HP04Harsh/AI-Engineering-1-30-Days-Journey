from dotenv import load_dotenv
import groq
import os

load_dotenv()

PERSONAS = {
    "1": {
        "role": "system",
        "content": "You are a helpful Pharmacist."
    },

    "2": {
        "role": "system",
        "content": "You are a helpful Doctor."
    },
    "3": {
        "role": "system",
        "content": "You are a helpful Lawyer."
    }
}

print("Please select a persona:")
for key, value in PERSONAS.items():
    print(f"{key}. {value['content']}") 

selected_persona = input("Enter the number of the persona you want to use: ")
if selected_persona not in PERSONAS:
    print("Invalid selection. Defaulting to Pharmacist.")
    selected_persona = "1"
        

client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
messages = [
    {"role": "system", "content": PERSONAS[selected_persona]['content']}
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

