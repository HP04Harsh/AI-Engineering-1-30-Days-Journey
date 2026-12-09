from mcp_manager import run_tool 

async def execute_action(action, state, tool_registry): 
    tool_name = action.get("action") 
    args = action.get("arguments") or {} # arguments nikal
    result = await run_tool(tool_registry, tool_name, args)
   
    if hasattr(result, "content"): 
        c = result.content 
        if isinstance(c, list) and len(c)>0 and hasattr(c[0], "text"): 
            return c[0].text 
        return str(c) 
    return str(result) 