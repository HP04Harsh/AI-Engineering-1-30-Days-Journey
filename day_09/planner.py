import os
import json
import groq
from dotenv import load_dotenv

load_dotenv()

# Groq Client setup
client = groq.Client(
    api_key=os.getenv("GROQ_API_KEY"),
)
MODEL = os.getenv("GROQ_MODEL")

# Tools ki info (parameters samet) format karna
def build_tool_descriptions(tools):
    descriptions = []
    for tool in tools:
        # Schema se inputs pata lagate hain (jaise a, b ya city)
        schema = getattr(tool, "inputSchema", {})
        properties = schema.get("properties", {}) if isinstance(schema, dict) else {}
        descriptions.append(f"- Tool: '{tool.name}' | Info: {tool.description} | Arguments needed: {list(properties.keys())}")
    return "\n".join(descriptions)

def planner(state, tools):
    tool_descriptions = build_tool_descriptions(tools)

    prompt = f"""
You are an AI planner. Decide the EXACT next tool and arguments to execute.

User Request: {state['user_request']}
Completed actions: {state['actions']}
Previous observations: {state['observations']}

Available Tools:
{tool_descriptions}

INSTRUCTIONS:
1. Return ONLY a valid JSON object.
2. If another tool is needed, respond like:
   {{"action": "tool_name", "arguments": {{"param": "value"}}}}
3. If all tasks are completed, respond like:
   {{"action": "FINISH", "arguments": {{}}}}
4. NEVER repeat actions already in 'Completed actions'.
"""

    # Groq API call with JSON mode
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a precise JSON-only decision planner."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}, # Yeh faltu baatein aane se rokega!
        temperature=0
    )

    content = response.choices[0].message.content.strip()
    
    try:
        return json.loads(content)
    except Exception:
        return {"action": "FINISH", "arguments": {}}