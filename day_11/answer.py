import os
import groq
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def format_answer(state):
    prompt = f"""
User asked: {state['user_request']}
Relevant Past Memories: {state['memories']}
Observations from tools: {state['observations']}

INSTRUCTIONS:
- Answer the user naturally and directly.
- If the answer comes from 'Relevant Past Memories', use that information accurately.
- Do NOT mention tools, state, memories, database, or background processes.
"""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()