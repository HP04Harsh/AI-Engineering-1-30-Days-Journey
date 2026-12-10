import os
import asyncio
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent

import mcp_client
from rag import retriever

load_dotenv()

# 1. Setup Groq Model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY")
)

# 2. Tool A: FastMCP Tool (Real-time current time)
@tool
def get_current_time() -> str:
    """Returns the current real-world date and time from MCP server."""
    async def _call():
        c = await mcp_client.connect()
        try:
            return await mcp_client.execute_tool(c, "current_time")
        finally:
            await mcp_client.disconnect(c)
    return asyncio.run(_call())

# 3. Tool B: RAG Knowledge Tool (Notes Search)
@tool
def search_notes(query: str) -> str:
    """Search private knowledge notes about MCP and architectures."""
    docs = retriever.invoke(query)
    return "\n\n".join([d.page_content for d in docs])

# List of tools
tools = [get_current_time, search_notes]

# 4. Create Agent (automatic tool-calling loop)
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="You are an intelligent assistant. Use search_notes for knowledge questions and get_current_time for time requests.",
)


def ask_agent(query: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": query}]})
    return result["messages"][-1].content

# 6. Run Queries
if __name__ == "__main__":
    print("\n================ TEST 1: RAG TOOL ================")
    resp1 = ask_agent("According to my notes, what is MCP?")
    print(f"\nFinal Answer:\n{resp1}\n")

    print("\n================ TEST 2: MCP TOOL ================")
    resp2 = ask_agent("What is the current date and time right now?")
    print(f"\nFinal Answer:\n{resp2}\n")

    print("\n================ TEST 3: BOTH TOOLS TOGETHER ================")
    resp3 = ask_agent("What is MCP according to notes, and what time is it right now?")
    print(f"\nFinal Answer:\n{resp3}\n")