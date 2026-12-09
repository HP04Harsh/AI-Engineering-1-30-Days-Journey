from pathlib import Path
from fastmcp import Client

client = Client(Path(__file__).parent / "server.py")

async def connect():
    await client.__aenter__()
    return client

async def disconnect(client):
    await client.__aexit__(None, None, None)

async def discover_tools(client):
    return await client.list_tools()

async def execute_tool(client, tool_name, arguments=None):
    if arguments is None:
        arguments = {}
    result = await client.call_tool(tool_name, arguments)
 
    if isinstance(result, list) and len(result) > 0 and hasattr(result[0], "text"):
        return result[0].text
    return str(result)