from llm import call_llm

def write_code(task, research, feedback=""):
    prompt = f"""You are a coding agent.
    Write Python code based on the task and the research.

    Task: {task}
    Research: {research}
    Previous reviewer feedback: {feedback or "None"}

    If reviewer feedback is provided, correct the identified problems.
    Return a short explanation and complete Python code."""

    return call_llm([{"role": "user", "content": prompt}])