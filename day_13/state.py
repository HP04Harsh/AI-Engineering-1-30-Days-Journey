def create_state(user_request): 
    return {
        "user_request": user_request,
        "current_step": 0, 
        "max_steps": 7, 
        "actions": [], 
        "observations": [], 
        "finished": False, 
        "final_answer": ""
        }

def can_continue(state): 
    return not state["finished"] and state["current_step"] < state["max_steps"]

def add_action(state, action): 
    state["actions"].append(action)

def add_observation(state, obs): 
    state["observations"].append(obs)

def next_step(state):
    state["current_step"] += 1

def finish(state, answer): 
    state["finished"] = True
    state["final_answer"] = answer