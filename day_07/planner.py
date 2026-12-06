import groq
import os
from dotenv import load_dotenv

load_dotenv()

client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """ 
You are the tool-routing engine of an autonomous AI Agent.
Your ONLY job is to inspect the user's request and decide which tool from the list below should be called.

Available Tools:
- get_weather: Call this when the user asks for a weather of city. automatically take the city name and send to tool.
- generate_password: Call this when the user asks for a secure password or secret key.

Rules:
1. Return ONLY the exact name of the tool (e.g., get_weather).
2. If no tool is needed (e.g., general conversation, greetings, coding help, explanations), return strictly: none
3. Do NOT include markdown, punctuation, quotation marks, or conversational filler. Return just the raw string.

"""

def choose_tool(user_request: str):
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages = [
            {"role":"system","content": SYSTEM_PROMPT },
            {"role":"user","content":user_request}
        ],
        temperature = 0.0
    )
    decision = response.choices[0].message.content.strip().lower()
    decision = decision.replace("`", "").replace('"', "").replace("'", "")
    return decision

