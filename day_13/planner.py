import os, json 
from groq import Groq 
from dotenv import load_dotenv 
load_dotenv() 
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile") 

def build_tool_descriptions(tools): 
    lines = [] 
    for t in tools: 
        schema = getattr(t, "input_schema", getattr(t, "inputSchema", {})) 
        lines.append(f"- {t.name}: {t.description} | Args: {schema}") 
    return "\n".join(lines) 

def planner(state, tools): #
    descs = build_tool_descriptions(tools) 
    
    prompt = f"""You are AI planner. Decide only next action.
    User: {state["user_request"]}
    Done: {state["actions"]}
    Seen: {state["observations"]}
    Tools:
    {descs}
    Rules: 
    choose ONE, never repeat, if done return FINISH.
    ONLY JSON like: {{"action": "tool_name or FINISH", "arguments": {{}}}}
    Example weather: {{"action": "get_weather", "arguments": {{"city": "Delhi"}}}}
    
    """
    resp = client.chat.completions.create(
        model=MODEL, 
        messages=[{"role": "user", "content": prompt}], 
        temperature=0, 
        response_format={"type": "json_object"}) 
    return json.loads(resp.choices[0].message.content) 