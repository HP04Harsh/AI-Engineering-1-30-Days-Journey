import asyncio
from crewai.tools import tool
from mcp_client import connect, disconnect, execute_tool

@tool("Get Current Time")
def mcp_current_time() -> str:
    """Returns the real-time date and time using MCP Server."""
    async def _fetch():
        client = await connect()
        try:
            return await execute_tool(client, "current_time")
        finally:
            await disconnect(client)

    return asyncio.run(_fetch())