import asyncio
import json
import os
from dotenv import load_dotenv
import groq
from client import connect, disconnect, get_tools, execute_tool

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))


def to_groq_tools(mcp_tools):
    return [
        {
            "type": "function",
            "function": {
                "name": t.name,
                "description": t.description or "",
                "parameters": t.input_schema,
            },
        }
        for t in mcp_tools
    ]


async def run_chat():
    mcp_client = await connect()
    try:
        mcp_tools = await get_tools(mcp_client)
        groq_tools = to_groq_tools(mcp_tools)
        messages = []
        messages = [
            {
               "role": "system",
               "content": (
                    "Use only the exact declared tools: add(a, b), multiply(a, b), get_weather(city). "
                    "Never invent tool names like 'tool' or parameter names like 'arg0'/'arg1'."
                ),
            } 
        ]
        print("Assistant ready! Type 'exit' or 'quit' to stop.\n")

        while True:
            user_msg = input("You: ").strip()
            if not user_msg:
                continue
            if user_msg.lower() in {"exit", "quit"}:
                break

            messages.append({"role": "user", "content": user_msg})

            while True:
                res = client.chat.completions.create(
                    model=os.getenv("GROQ_MODEL"),
                    messages=messages,
                    tools=groq_tools,
                )
                msg = res.choices[0].message

                if not msg.tool_calls:
                    messages.append({"role": "assistant", "content": msg.content or ""})
                    print(f"Assistant: {msg.content}\n")
                    break

                messages.append(msg)
                for call in msg.tool_calls:
                    args = json.loads(call.function.arguments or "{}")
                    result = await execute_tool(mcp_client, call.function.name, args)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": str(result),
                    })
    finally:
        await disconnect(mcp_client)


if __name__ == "__main__":
    asyncio.run(run_chat())