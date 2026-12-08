import groq
from dotenv import load_dotenv
import os
import json

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))

def build_description(tools):
    description = []
    for tool in tools:
        schema = getattr(tool, "input_schema", getattr(tool, "inputSchema", {}))
        properties = schema.get("properties", {}) if isinstance(schema, dict) else {}
        description.append(f"- Tool: '{tool.name}' | Info: {tool.description} | Arguments: {list(properties.keys())}")
    return "\n".join(description)

def planner(state,tools):
    tool_descriptions = build_description(tools)

    prompt = f"""
    You are an AI planner. Your job is to pick a PENDING task and select the best tool.

    User Goal: {state['user_request']}
    Task List with Status: {state['tasks']}
    Completed actions: {state['actions']}
    Previous observations: {state['observations']}

    Available Tools:
    {tool_descriptions}

    RULES:
    1. Look at 'Task List'. Pick ONLY ONE task whose status is 'pending'.
    2. Select the best tool and arguments to complete that pending task.
    3. If ALL tasks are 'completed', return:
    {{"action": "FINISH", "task": "None", "arguments": {{}}}}
    4. Otherwise, respond in this JSON format:
    {{"action": "tool_name", "task": "Exact Pending Task Name", "arguments": {{"param": "val"}}}}
    """

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[
            {"role": "system", "content": "You return strictly valid JSON."},
            {"role": "user", "content": prompt}
        ]
    )
    content = response.choices[0].message.content.strip()
    try:
        if "```" in content:
            content = content.split("```")[1].replace("json", "").strip()
        return json.loads(content)
    except Exception:
        return {"action": "FINISH", "task": "None", "arguments": {}}