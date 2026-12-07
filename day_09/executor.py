from client import execute_tool

async def execute_action(action_data, state, mcp_client):
    tool_name = action_data.get("action")
    arguments = action_data.get("arguments", {})

    result = await execute_tool(mcp_client, tool_name, arguments)

    if hasattr(result, "content") and result.content:
        return result.content[0].text
    
    return str(result)