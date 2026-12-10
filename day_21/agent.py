import json
from tools import (
    client, MODEL, research_notes,
    search_web, read_webpage, add_research_note, verify_finding
)

def make_tool(name, desc, params):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": desc,
            "parameters": {
                "type": "object",
                "properties": {p: {"type": "string"} for p in params},
                "required": params
            }
        }
    }

TOOLS = [
    make_tool("search_web", "Search the web", ["query"]),
    make_tool("read_webpage", "Read text from a URL", ["url"]),
    make_tool("add_research_note", "Save finding to diary", ["source", "finding", "evidence"]),
    make_tool("verify_finding", "Verify if evidence supports finding", ["source", "finding", "evidence"])
]

TOOL_MAP = {
    "search_web": search_web,
    "read_webpage": read_webpage,
    "add_research_note": add_research_note,
    "verify_finding": verify_finding
}

def create_research_plan(request: str):
    prompt = f"Create a short 3-step research plan for: {request}"
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content.strip()

def generate_report(request: str):
    verified = [n for n in research_notes if n["verified"]]
    notes_to_use = verified if verified else research_notes
    prompt = f"""Write a professional Research Report in Markdown format.
Use clear ## Headings (Executive Summary, Key Findings, Limitations, Conclusion, Sources) and - Bullet points.
Do not use HTML tags. Do not invent fake URLs.
Topic: {request}
Collected Notes: {json.dumps(notes_to_use)}"""

    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return resp.choices[0].message.content.strip()

def research_agent(request: str, max_steps: int = 5, progress_callback=None):
    research_notes.clear()  # Har nayi research par purane notes saaf karo

    def emit(event_type: str, message: str):
        print(f"[{event_type.upper()}] {message}")
        if progress_callback:
            progress_callback({"type": event_type, "message": message})

    # 1. Create Plan
    emit("status", "Creating research plan...")
    plan = create_research_plan(request)
    emit("plan", "Research plan created")

    messages = [
        {"role": "system", "content": "You are a Research Agent. Search web, read pages, save notes using add_research_note, and verify them using verify_finding."},
        {"role": "user", "content": f"Request: {request}\nPlan:\n{plan}"}
    ]

    # 2. Agent Loop
    for step in range(max_steps):
        emit("step", f"Agent thinking (Step {step + 1}/{max_steps})...")
        resp = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
        msg = resp.choices[0].message
        messages.append(msg)

        if not msg.tool_calls:
            break

        for call in msg.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)

            if name == "verify_finding":
                emit("verify", "Verifying research evidence...")
            else:
                emit("tool", f"Using tool: {name}")

            result = TOOL_MAP[name](**args)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(result)
            })
            emit("tool_done", f"Completed: {name}")

        # Early exit: Agar 2 verified notes mil gaye toh jaldi report bana do
        verified_count = len([n for n in research_notes if n["verified"]])
        if verified_count >= 2:
            emit("status", "Target verified findings reached!")
            break

    # 3. Generate Final Report
    emit("status", "Synthesizing final Markdown report...")
    report = generate_report(request)
    return report