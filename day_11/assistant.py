import os
import asyncio
import groq
from dotenv import load_dotenv
from client import get_client,discover_tools
from planner import planner
from executor import execute_action
from loop import run_agent
from memory import create_database

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))

def format_answer(state):
    prompt = f"""
    Relevant past memories:
    {state['memories']}

    User asked: {state['user_request']}
    Actions performed: {state['actions']}
    Observations (Results got): {state['observations']}

    Answer the user naturally and accurately using the past memories and observations when relevant.
    Do NOT mention internal planning, state, memories, or tool names. Just give the final helpful response.

    """
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()



async def main():

    create_database()

    async with get_client() as mcp_client:
      
      tools = await discover_tools(mcp_client)    
      print("✅ Available Tools:", [t.name for t in tools])

      while True:
        user_request = input("You: ").lower().strip()
        
        if user_request in ["exit","quit","bye"]:
            break


        args = {}
        final_agent = await run_agent(
            user_request = user_request,
            planner = planner,
            execute_action  = execute_action,
            format_answer=format_answer,
            tools=tools,
            mcp_client=mcp_client,
            args=args
        )        

        print("\n🎉 Final Answer:\n", final_agent["final_answer"])
        
        

if __name__ == "__main__":
    asyncio.run(main())        