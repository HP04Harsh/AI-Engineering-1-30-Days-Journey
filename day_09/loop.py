from state import create_state, add_action, record_observation, next_step, can_continue, finish

async def run_agent_loop(user_request, planner, execute_action, format_answer, tools, mcp_client):
    
    state = create_state(user_request)

    while can_continue(state):
        
        # --- THINK ---
        action_data = planner(state, tools) # Yeh dictionary dega: {'action': 'add', 'arguments': {...}}
        
        # Dictionary se tool ka naam nikal lo
        tool_name = action_data.get("action")
        arguments = action_data.get("arguments", {})

        print(f"🤖 Planner selected: {tool_name} with {arguments}") 

        # --- YAHAN FIX KIYA HAI ---
        # Ab hum tool_name check kar rahe hain, puri dictionary nahi!
        if tool_name == "FINISH":
            final_ans = format_answer(state)
            finish(state, final_ans)
            break 

        # --- ACT ---
        # Tool execute karo (action_data bheja jisme arguments bhi hain)
        observation = await execute_action(action_data, state, mcp_client)

        # --- OBSERVE ---
        # State mein note kar lo ki kya run hua aur kya result aaya
        add_action(state, f"{tool_name}({arguments})")
        record_observation(state, tool_name, observation)

        next_step(state)

    return state