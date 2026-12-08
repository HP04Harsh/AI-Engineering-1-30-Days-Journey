from state import *
from decomposer import decompose_task

async def run_agent(user_request, planner, execute_action, format_answer, tools, mcp_client,args):
    
    state = create_state(user_request)

    task_list = decompose_task(user_request)
    print("\n📋 To-Do List (Tasks):")
    for t in task_list:
        add_task(state, t)
        print(f"  ⏳ [Pending] {t}")
    print("-" * 40)


    while can_continue(state):
        
        decision = planner(state, tools)
        tool_name = decision.get("action")
        current_task = decision.get("task")
        arguments = decision.get("arguments", {})

        if tool_name == "FINISH":
            print("\n🏁 All tasks finished!")
            final_ans = format_answer(state)
            finish(state, final_ans)
            break

        print(f"👉 Working on: '{current_task}' | Tool: '{tool_name}' {arguments}")

        observation = await execute_action(decision, state, mcp_client, arguments)

        complete_task(state, current_task)
        print(f"  ✅ Completed: '{current_task}'")

        add_action(state, f"{tool_name}({arguments})")
        record_observations(state, tool_name, observation)

        next_step(state)

    return state