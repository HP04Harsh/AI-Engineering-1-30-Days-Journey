import os
from dotenv import load_dotenv
import groq
from planner import choose_tool
from tools import  generate_password, get_weather

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))

available_tools = {
    "generate_password": generate_password,
    "get_weather": get_weather
}



while True:
    query = input("You: ").lower().strip()

    if not query:
        continue   

    if query == "exit" or query == "bye":
        print("Agent: GoodBye! 😊")
        break
 

    if any(word in query for word in ["weather", "temperature", "mausam"]):
        choosen_tool = "get_weather"
    elif any(word in query for word in ["password", "passcode", "secret key"]):
        choosen_tool = "generate_password"
    else:
        choosen_tool = choose_tool(query)

    if choosen_tool in available_tools:
        print(f"Agent executing {choosen_tool}")

        tool_output = available_tools[choosen_tool]()

        synthesis_prompt = f"""The user asked: "{query}"
                               I executed the internal system tool '{choosen_tool}', and it returned: "{tool_output}"

                               Formulate a natural, friendly, and concise final response to the user based on this data.
                               Never expose tool names or technical details unless asked."""    

        response = client.chat.completions.create(
                model=os.getenv("GROQ_MODEL"),
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful, polished AI agent.",
                    },
                    {"role": "user", "content": synthesis_prompt},
                ],
                temperature=0.7,
            )
        print(f"Agent: {response.choices[0].message.content}\n")

    else:
        # Direct Conversation Branch (No tool needed)
        print("[Agent Plan] No tool required. Answering with core knowledge.")

        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL"),
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful, direct AI assistant.",
                    },
                    {"role": "user", "content": query},
                ],
                temperature=0.7,
            )
        print(f"Agent: {response.choices[0].message.content}\n")

    print("-" * 60)
                       
