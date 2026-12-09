import json
from llm import call_llm
from logger import logger
from state import create_state
from research_agent import research
from coding_agent import write_code
from reviewer_agent import review

MAX_REVISIONS = 3
MAX_STEPS = 10

def build_compact_context(state):
    return {
        "has_research": bool(state["research"]),
        "has_code": bool(state["code"]),
        "has_review": bool(state["review"]),
        "review_status": state["review"]["status"] if state["review"] else "none",
        "history": state["history"],
        "revision_count": state["revision_count"]
    }

def choose_worker(state):
    context = build_compact_context(state)
    prompt = f"""You are the manager agent. Decide which worker should act next.

Task: {state['task']}
Current Context: {json.dumps(context)}
Max Revisions Allowed: {MAX_REVISIONS}

Available Workers: research, coding, review, finish

Rules:
1. Choose 'research' if has_research is False.
2. Choose 'coding' if has_research is True but has_code is False.
3. If review_status is 'needs_revision' and revision_count < {MAX_REVISIONS}, choose 'coding'.
4. If has_code is True and (has_review is False or history[-1] == 'coding'), choose 'review'.
5. If review_status is 'approved' or revision_count >= {MAX_REVISIONS}, choose 'finish'.

Return ONLY valid JSON: {{"worker": "research" | "coding" | "review" | "finish"}}"""

    response = call_llm(
        [{"role": "user", "content": prompt}], 
        response_format={"type": "json_object"}
    )
    
    try:
        worker = json.loads(response).get("worker", "").lower().strip()
    except Exception:
        worker = ""

    if worker not in ["research", "coding", "review", "finish"]:
        if not state["research"]:
            worker = "research"
        elif not state["code"]:
            worker = "coding"
        elif not state["review"]:
            worker = "review"
        else:
            worker = "finish"

    return worker

def run_manager(task):
    logger.info(f"Starting manager for task: {task[:60]}...")
    state = create_state(task)
    step = 0

    while step < MAX_STEPS:
        step += 1
        worker = choose_worker(state)
        logger.info(f"Manager selected worker: {worker}")

        if worker == "research":
            state["research"] = research(state["task"])
            state["history"].append("research")

        elif worker == "coding":
            feedback = ""
            if state["review"]:
                feedback = state["review"].get("feedback", "")
                state["revision_count"] += 1

            if state["revision_count"] > MAX_REVISIONS:
                logger.info("Maximum revision limit reached. Stopping revisions.")
                break

            state["code"] = write_code(state["task"], state["research"], feedback)
            state["history"].append("coding")

        elif worker == "review":
            state["review"] = review(state["task"], state["code"])
            state["history"].append("review")

        elif worker == "finish":
            logger.info("Task marked finished by Manager.")
            break

    return state