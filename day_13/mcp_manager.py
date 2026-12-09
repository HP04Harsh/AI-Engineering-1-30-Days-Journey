from typing import Any
from fastmcp import Client
from client import connect, disconnect, discover_tools, execute_tool


async def create_tool_registry(servers: list[str]) -> tuple[list[Client], dict[str, dict[str, Any]]]:
    clients: list[Client] = []
    tool_registry: dict[str, dict[str, Any]] = {}

    try:
        for srv in servers:
            client = await connect(srv)
            clients.append(client)
            tools = await discover_tools(client)
            for tool in tools:
                tool_registry[tool.name] = {"client": client, "tool": tool}
    except Exception:
        await close_servers(clients)
        raise

    return clients, tool_registry


async def close_servers(clients: list[Client]) -> None:
    for client in reversed(clients):
        try:
            await disconnect(client)
        except Exception:
            pass


async def run_tool(
    tool_registry: dict[str, dict[str, Any]],
    tool_name: str,
    arguments: dict[str, Any] | None = None,
):
    entry = tool_registry.get(tool_name)
    if entry is None:
        raise ValueError(f"Unknown tool: {tool_name}")

    client = entry["client"]
    return await execute_tool(client, tool_name, arguments or {})