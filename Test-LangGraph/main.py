import os
from datetime import datetime
from typing import TypedDict
from groq import Groq
from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command


load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class State(TypedDict):
    question: str
    answer: str



def brain_node(state: State):
    print("\n🤖 [Brain Node] Thinking...")
    prompt = f"If you need the current time to answer, reply ONLY 'NEED_TIME'. Otherwise answer normally: {state['question']}"
    resp = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[{"role": "user", "content": prompt}]
    )
    return {"answer": resp.choices[0].message.content.strip()}


def tool_node(state: State):
    decision = interrupt("Allow agent to check system clock? (yes/no)")

    if decision.lower() == "yes":
        now = datetime.now().strftime("%I:%M:%S %p")
        print(f"⚙️ [Tool Node] Clock read: {now}")
        return {"question": f"{state['question']} (Clock time is {now}. Now give final answer)"}
    else:
        print("❌ [Tool Node] Permission Denied!")
        return {"question": "User denied permission to check clock. Politely inform them."}

def router(state: State):
    if "NEED_TIME" in state["answer"]:
        return "tool"
    return END

builder = StateGraph(State)
builder.add_node("brain", brain_node)
builder.add_node("tool", tool_node)

builder.add_edge(START, "brain")
builder.add_conditional_edges("brain", router, {"tool": "tool", END: END})
builder.add_edge("tool", "brain") 
graph = builder.compile(checkpointer=MemorySaver())


if __name__ == "__main__":
    config = {"configurable": {"thread_id": "1"}}
    que = input("\nAsk something: ") or "What is the current time?"

    res = graph.invoke({"question": que, "answer": ""}, config)

    if "__interrupt__" in res:
        ans = input(f"\n⚠️ [HUMAN PERMISSION] {res['__interrupt__'][0].value}: ")
        res = graph.invoke(Command(resume=ans), config)

    print("\n✅ FINAL ANSWER:", res["answer"])
   


