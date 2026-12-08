from client import execute_tool

async def execute_action(state,action,mcp_client,args):
    result = await execute_tool(mcp_client,action,args) 
    if hasattr(result,"content") and result.content:
        return result.content[0].text
    return str(result)    