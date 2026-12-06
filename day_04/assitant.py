from dotenv import load_dotenv
import groq
import os
from tools import generate_password, get_weather
import json

load_dotenv()
        
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))


messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]


available_tools = {
    "password_generator": generate_password,
    "weather_fetcher": get_weather
}


tools_schema = [
    {
        "type": "function",
        "function": { 
            "name": "password_generator",
            "description": "Generate a random password.",
            "parameters": {
                "type": "object",
                "properties": {
                    "length": {
                        "type": "integer",
                        "description": "The length of the password to generate.",
                    },
                },
                "required": ["length"],
            },
        },
    },
    {
        "type": "function",
        "function": {  # <-- Same wrapper needed here for weather_fetcher
            "name": "weather_fetcher",
            "description": "Fetch the current weather for a given city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The name of the city to fetch weather for.",
                    },
                },
                "required": ["city"],
            },
        },
    },
]

# FORMATTING THE TOOLS SCHEMA FOR THE MODEL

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
        messages=messages,
        tools=tools_schema,
        tool_choice="auto"
    )
    ai_message = response.choices[0].message 

    if ai_message.tool_calls:
        
        for tool_call in ai_message.tool_calls:
            tool_name = tool_call.function.name
            tool_args = json.loads(tool_call.function.arguments or "{}")

            print(f"AI: Calling tool '{tool_name}' with arguments: {tool_args}")

            tool_result = available_tools[tool_name](**tool_args)
            print(f"AI: Tool '{tool_name}' returned: {tool_result}")


            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,  
                "name": tool_name,
                "content": str(tool_result),
            })
        
        final_response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL"),
            messages=messages
        )
        print(f"AI: {final_response.choices[0].message.content} ")
    else:
        print(f"AI: {ai_message.content} ")    
