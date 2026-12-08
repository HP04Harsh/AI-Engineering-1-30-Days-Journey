# client.py
from pathlib import Path
from fastmcp import Client


def get_client():
    return Client(Path("server.py"))


async def discover_tools(client: Client):
    return await client.list_tools()


async def execute_tool(client: Client, tool_name, args=None):
    if args is None:
        args = {}
    return await client.call_tool(tool_name, args)