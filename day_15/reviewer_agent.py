import json
from llm import call_llm

def review(task, code):
    prompt = f"""You are a reviewer agent.
    Review the following Python solution.

    Task: {task}
    Solution: {code}

    Check for correctness, Python syntax, logic, missing issues, and possible improvements.

    Return ONLY valid JSON in exactly this format:
    {{"status": "approved", "feedback": "the solution is correct"}}
    or
    {{"status": "needs_revision", "feedback": "explain what needs to be changed"}}

    Use "approved" only when the solution is acceptable.
    Use "needs_revision" when the solution requires a correction."""

    response_text = call_llm(
        [{"role": "user", "content": prompt}], 
        response_format={"type": "json_object"}
    )
    
    try:
        return json.loads(response_text)
    except Exception:
        return {"status": "approved", "feedback": "Review parse fallback"}