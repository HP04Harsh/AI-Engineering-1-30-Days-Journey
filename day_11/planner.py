import os
import json
import groq
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")


def build_tool_descriptions(tools):
    descriptions = []
    for tool in tools:
        schema = getattr(tool, "input_schema", getattr(tool, "inputSchema", {}))
        properties = schema.get("properties", {}) if isinstance(schema, dict) else {}
        descriptions.append(f"- Tool: '{tool.name}' | Info: {tool.description} | Args: {list(properties.keys())}")
    return "\n".join(descriptions)

def planner(state, tools):
    tool_descriptions = build_tool_descriptions(tools)

    prompt = f"""
    You are an AI planner. Decide the next action.

    User Request: {state['user_request']}
    Relevant Past Memories: {state['memories']}
    Pending Tasks: {[t for t in state['tasks'] if t['status'] == 'pending']}
    Completed Actions: {state['actions']}

    Available Tools:
    {tool_descriptions}

    RULES:
    1. If the request can be answered directly using 'Relevant Past Memories' or general knowledge without any tools, return:
    {{"action": "FINISH", "task": "None", "arguments": {{}}}}
    2. If all tasks are completed, return:
    {{"action": "FINISH", "task": "None", "arguments": {{}}}}
    3. Otherwise, pick ONE pending task and return the tool needed:
    {{"action": "tool_name", "task": "task_name", "arguments": {{"param": "val"}}}}
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a JSON-only planner."},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    content = response.choices[0].message.content.strip()
    try:
        if "```" in content:
            content = content.split("```")[1].replace("json", "").strip()
        return json.loads(content)
    except Exception:
        return {"action": "FINISH", "task": "None", "arguments": {}}    