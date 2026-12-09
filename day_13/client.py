from contextlib import AsyncExitStack
from pathlib import Path
from typing import Any
from fastmcp import Client

_stacks: dict[int, AsyncExitStack] = {}


def _resolve_target(server: str) -> str | Path:
    if server.startswith(("http://", "https://")):
        return server
    return Path(server).resolve()


async def connect(server: str) -> Client:
    target = _resolve_target(server)
    client = Client(target)

    stack = AsyncExitStack()
    try:
        await stack.enter_async_context(client)
    except Exception:
        await stack.aclose()
        raise

    _stacks[id(client)] = stack
    return client


async def disconnect(client: Client) -> None:
    stack = _stacks.pop(id(client), None)
    if stack is not None:
        await stack.aclose()


async def discover_tools(client: Client):
    if not client.is_connected():
        async with client:
            return await client.list_tools()
    return await client.list_tools()


async def execute_tool(
    client: Client,
    tool_name: str,
    arguments: dict[str, Any] | None = None,
):
    if not client.is_connected():
        async with client:
            return await client.call_tool(tool_name, arguments or {})
    return await client.call_tool(tool_name, arguments or {})