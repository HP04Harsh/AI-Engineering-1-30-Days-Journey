from state import *
import json

async def run_agent(user_request, planner, execute_action, format_answer, tools, mcp_client,args):
    state =  create_state(user_request)

    while can_continue(state):

        action, tool_args = planner(state, tools)
        
        print(f"🤖 Planner selected: {action} with args: {tool_args}")

        if action == "FINISH":
            final_ans = format_answer(state)
            finish(state, final_ans)
            break

        observation = await execute_action(state, action, mcp_client, tool_args)
        add_action(state,action)
        record_observations(state, action, observation)
        next_step(state)
    return state