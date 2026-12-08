from client import execute_tools


async def execute_action(decision, state, mcp_client, args):
    tool_name = decision.get("action")
    result = await execute_tools(mcp_client, tool_name, args)
    if hasattr(result, "content") and result.content:
        return result.content[0].text
    return str(result)