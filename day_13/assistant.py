import asyncio, os 
from pathlib import Path 
from groq import Groq
from dotenv import load_dotenv 
from mcp_manager import create_tool_registry, close_servers 
from loop import run_agent_loop 
from planner import planner 
from executor import execute_action 

load_dotenv()
gclient = Groq(api_key=os.getenv("GROQ_API_KEY")) 
MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

def format_answer(state): 
    prompt = f"User asked: {state['user_request']}. Observations: {state['observations']}. Give natural final answer."
    r = gclient.chat.completions.create(
        model=MODEL, 
        messages=[{"role":"user","content":prompt}], 
        temperature=0) 
    return r.choices[0].message.content #

async def main():
    base = Path(__file__).parent 
    servers = [str(base/"time_server.py"), str(base/"weather_server.py")] 
    clients, tool_registry = await create_tool_registry(servers) 
    tools = [e["tool"] for e in tool_registry.values()] 
    print("Available tools:", [t.name for t in tools])
    try:
        q = input("User question: ") 
        fs = await run_agent_loop(q, planner, execute_action, format_answer, tools, tool_registry) 
        print("Final:", fs["final_answer"]) 
    finally:
        await close_servers(clients) 

if __name__ == "__main__": 
    asyncio.run(main()) 