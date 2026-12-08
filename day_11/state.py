def create_state(user_request:str=None,max_steps:int=5):
    return {
        "user_request": user_request,
        "tasks":[],
        "current_task": None,
        "max_steps": max_steps,
        "current_step": 0,
        "actions":[],
        "memories":[],
        "observations":[],
        "finished": False,
        "final_answer": ""
    }

def add_memory(state, memory_item):
    state["memories"].append(memory_item)    

def add_task(state,task_name):
    state["tasks"].append({
        "task": task_name,
        "status": "pending"
    })    

def complete_task(state,task_name):
    for t in state["tasks"]:
        if t["task"]=="task_name":
            t["status"]="completed"
            break

def add_action(state,action):
    state["actions"].append(action)

def record_observation(state,action,observation):
    state["observations"].append({
        "state":state["current_step"],
        "action":action,
        "observation":observation
    }) 

def next_step(state):
    state["current_step"] += 1

def can_continue(state):
    return (not state["finished"]) and (state["current_step"] < state["max_steps"])

def finish(state,answer):
    state["finished"]=True
    state["final_answer"]=answer

