import os
import asyncio
import groq
from dotenv import load_dotenv
from client import connect, discover_tools, disconnect
from planner import planner
from executor import execute_action
from loop import run_agent_loop

load_dotenv()

client = groq.Client(
    api_key=os.getenv("GROQ_API_KEY"),
)
MODEL = os.getenv("GROQ_MODEL")

def format_answer(state):
    prompt = f"""
User asked: {state['user_request']}
Actions performed: {state['actions']}
Observations (Results got): {state['observations']}

Answer the user naturally based on the observations.
Do NOT mention internal planning, state, or tool names. Just give the final helpful response.
"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()

async def main():
    mcp_client = await connect()
    tools = await discover_tools(mcp_client)
    print("✅ Available Tools:", [t.name for t in tools])


    user_request = input("\n💬 Ask something: ")

    final_state = await run_agent_loop(
        user_request=user_request,
        planner=planner,               # Planner function
        execute_action=execute_action, # Executor function 
        format_answer=format_answer,   # Formatter function
        tools=tools,
        mcp_client=mcp_client
    )

    print("\n🎉 Final Answer:\n", final_state["final_answer"])

    await disconnect(mcp_client)

if __name__ == "__main__":
    asyncio.run(main())