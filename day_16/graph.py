from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt

from state import AgentState
from llm import call_groq
from mcp_client import execute_tool

# ==========================================
# 1. NODE FUNCTIONS (Sabhi async hain)
# ==========================================

def make_planner_node(tools):
    tool_names = [t.name for t in tools]
    tool_info = "\n".join([f"- {t.name}: {t.description}" for t in tools])

    async def planner(state: AgentState):
        prompt = f"""You are an AI planner.
User Request: {state['user_request']}
Actions done so far: {state['actions']}
Past Observations: {state['observations']}

Tools available:
{tool_info}

What should be the single next action?
Reply with ONLY the exact tool name ({', '.join(tool_names)}) or reply 'finish' if the task is done."""

        response = call_groq(prompt).strip().lower()

        chosen_action = "finish"
        for name in tool_names:
            if name in response:
                chosen_action = name
                break

        print(f"\n[Planner] Selected: {chosen_action}")
        return {"action": chosen_action}

    return planner


# async def hone ki wajah se context loss nahi hoga
async def approval_node(state: AgentState):
    current_action = state["action"]

    # Graph yahan pause hokar user decision ka wait karega
    user_decision = interrupt({
        "question": f"Approve tool execution for: '{current_action}'?",
        "action": current_action
    })

    return {"approval": str(user_decision).strip().lower()}


def make_tool_node(client):
    async def tool_runner(state: AgentState):
        action_to_run = state["action"]
        print(f"[Tool Node] Running tool: {action_to_run}...")

        result = await execute_tool(client, action_to_run)
        print(f"[Tool Node] Output: {result}")

        updated_observations = list(state.get("observations", []))
        updated_observations.append({
            "step": state["current_step"],
            "tool": action_to_run,
            "output": result
        })

        updated_actions = list(state.get("actions", []))
        updated_actions.append(action_to_run)

        return {
            "observations": updated_observations,
            "actions": updated_actions,
            "current_step": state["current_step"] + 1,
            "action": ""
        }

    return tool_runner


async def answer_node(state: AgentState):
    prompt = f"""User Request: {state['user_request']}
Collected Data: {state['observations']}

Write a clear, friendly final answer to the user based on the collected data."""

    final_text = call_groq(prompt)
    print("\n[Answer Node] Final answer generated.")
    return {
        "final_answer": final_text,
        "finished": True
    }


# ==========================================
# 2. ROUTING FUNCTIONS
# ==========================================

def decide_after_planner(state: AgentState):
    if state["action"] == "finish":
        return "go_to_answer"
    return "go_to_approval"


def decide_after_approval(state: AgentState):
    if state.get("approval") == "yes":
        return "go_to_tool"
    return "go_to_answer"


def decide_after_tool(state: AgentState):
    if state["current_step"] >= state["max_steps"]:
        print("[Router] Max steps limit reached.")
        return "go_to_answer"
    return "go_to_planner"


# ==========================================
# 3. BUILD GRAPH
# ==========================================

def build_graph(tools, client):
    workflow = StateGraph(AgentState)

    workflow.add_node("planner", make_planner_node(tools))
    workflow.add_node("approval", approval_node)
    workflow.add_node("tool", make_tool_node(client))
    workflow.add_node("answer", answer_node)

    workflow.add_edge(START, "planner")

    workflow.add_conditional_edges(
        "planner",
        decide_after_planner,
        {"go_to_approval": "approval", "go_to_answer": "answer"}
    )

    workflow.add_conditional_edges(
        "approval",
        decide_after_approval,
        {"go_to_tool": "tool", "go_to_answer": "answer"}
    )

    workflow.add_conditional_edges(
        "tool",
        decide_after_tool,
        {"go_to_planner": "planner", "go_to_answer": "answer"}
    )

    workflow.add_edge("answer", END)

    return workflow.compile(checkpointer=MemorySaver())