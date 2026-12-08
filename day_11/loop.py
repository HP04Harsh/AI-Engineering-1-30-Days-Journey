from state import create_state, add_memory, add_task, complete_task, add_action, record_observation, next_step, can_continue, finish
from decomposer import decompose_task
from memory import search_semantic_memories, save_memory, save_semantic_memory
from extractor import extract_memory

async def run_agent(user_request, planner, execute_action, format_answer, tools, mcp_client,args):
    
  
    state = create_state(user_request)

    past_memories = search_semantic_memories(user_request, top_k=5)
    if past_memories:
        print(f"🧠 Retrieved Memories: {past_memories}")
        for m in past_memories:
            add_memory(state, m)

    
    task_list = decompose_task(user_request)
    for t in task_list:
        add_task(state, t)

    
    while can_continue(state):
        decision = planner(state, tools)
        tool_name = decision.get("action")
        current_task = decision.get("task")
        arguments = decision.get("arguments", {})

        if tool_name == "FINISH":
            final_ans = format_answer(state)
            finish(state, final_ans)

            save_memory(user_request, final_ans)

            fact = extract_memory(user_request, final_ans)
            if fact:
                print(f"📌 Important Fact Saved: '{fact}'")
                save_semantic_memory(fact)

            break 

        print(f"👉 Working on: '{current_task}' | Tool: '{tool_name}'")
        observation = await execute_action(decision, state, mcp_client,arguments)
        complete_task(state, current_task)
        add_action(state, f"{tool_name}({arguments})")
        record_observation(state, tool_name, observation)
        next_step(state)

    return state