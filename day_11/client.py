from fastmcp import Client
from pathlib import Path

def get_client():
    return Client(Path("server.py"))

async def discover_tools(client:Client):
    tools = await client.list_tools()
    return tools

async def execute_tools(client:Client,tool_name,args=None) :
    if args is None:
        args = {}
    result = await client.call_tool(tool_name,args)
    return result

