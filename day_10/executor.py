from client import execute_tool


async def execute_action(decision, state, mcp_client, args):
    tool_name = decision.get("action")
    result = await execute_tool(mcp_client, tool_name, args)
    if hasattr(result, "content") and result.content:
        return result.content[0].text
    return str(result)