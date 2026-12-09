from state import create_state, can_continue, add_action, add_observation, next_step, finish 

async def run_agent_loop(user_request, planner, execute_action, format_answer, tools, tool_registry): 
    state = create_state(user_request)
    while can_continue(state): 
        action = planner(state, tools) 
        tool_name = action.get("action") 
        if tool_name == "FINISH":
            answer = format_answer(state) 
            finish(state, answer) #
            break 
        observation = await execute_action(action, state, tool_registry) 
        add_action(state, action) 
        add_observation(state, observation) 
        next_step(state)
    return state