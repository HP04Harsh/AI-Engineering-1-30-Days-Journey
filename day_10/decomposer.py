import os
import json
import groq
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def decompose_task(user_request):
    prompt = f"""
    You are a task decomposition expert. 
    Break the user request into a simple JSON array of small independent tasks.

    User Request: "{user_request}"

    INSTRUCTIONS:
    1. Return ONLY a valid JSON list of strings.
    2. Example output:
    ["Get weather of gondia", "Add numbers 20 and 50"]
    
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You output ONLY a raw JSON array of task strings."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content.strip()

    try:
        if "```" in content:
            content = content.split("```")[1].replace("json", "").strip()
        data = json.loads(content)
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            for val in data.values():
                if isinstance(val, list):
                    return val
    except Exception:
        pass
    
    return [user_request]