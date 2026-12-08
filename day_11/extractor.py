import os
import groq
from dotenv import load_dotenv

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))

def extract_memory(user_msg, assistant_msg):
    prompt = f"""
        You are a memory extraction system. Determine if the conversation
        contains useful long-term personal facts about the user (e.g., name, preferences, goals, background, skills).

        Conversation:
        User: "{user_msg}"
        Assistant: "{assistant_msg}"

        RULES:
        1. If it contains a useful permanent fact, extract it as a short simple sentence (e.g., "User's name is Pankaj", "User is learning Python").
        2. Do NOT remember temporary things like current time, greetings, math calculations, weather queries.
        3. If there is NOTHING useful to remember, return ONLY the word: NONE.
    """
    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL"),
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    fact = response.choices[0].message.content.strip()

    if "NONE" in fact.upper() or len(fact) == 0:
        return None
    return fact