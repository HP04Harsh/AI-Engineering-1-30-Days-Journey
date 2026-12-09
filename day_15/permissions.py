TOOL_PERMISSIONS = {
    "research": ["get_weather", "read_file"],  
    "coding": ["read_file"],                  
    "reviewer": ["read_file"],                
    "manager": ["get_weather", "read_file"]    
   
}

def is_tool_allowed(agent_name: str, tool_name: str) -> bool:
    """ Check the permission """
    allowed_tools = TOOL_PERMISSIONS.get(agent_name, [])
    return tool_name in allowed_tools