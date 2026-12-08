import groq
from dotenv import load_dotenv
import os
import json

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))

def build_description(tools):
    description = []
    for tool in tools:
        description.append(f"- {tool.name}: {tool.description}")
    return "\n".join(description)

def planner(state,tools):
    tool_descriptions = build_description(tools)

    prompt = f"""
    You are an AI planner. Decide ONLY the next action and its arguments.

    User request: {state['user_request']}
    Completed actions so far: {state['actions']}
    Previous observations (results): {state['observations']}

    Available tools:
    {tool_descriptions}

    Rules:
    1. Choose ONLY ONE next action or "FINISH".
    2. NEVER repeat an action already in 'Completed actions'.
    3. If the user's request is already satisfied in 'Previous observations', return "FINISH".
    4. Return ONLY valid JSON with keys "action" and "args". No extra text.
       Example: {{"action": "total_bill", "args": {{"qty": 1, "price": 500}}}}
       Example: {{"action": "get_weather", "args": {{"city": "gondia"}}}}
       Example: {{"action": "FINISH", "args": {{}}}}
    """   

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[
            {"role": "system", "content": "You return strictly valid JSON."},
            {"role": "user", "content": prompt}
        ]
    )
    data = json.loads(response.choices[0].message.content.strip())
    return data.get("action", "FINISH"), data.get("args") or {}