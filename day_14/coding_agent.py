import os
from dotenv import load_dotenv
import groq

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def coding(task, research, feedback=""):
    prompt = f"""
    You are a coding agent.                        
    Write Python code based on the task and the research.            
    Task: {task}                                                     
    Research: {research}                                              
    Previous reviewer feedback: {feedback or "None"}                  
    If reviewer feedback is provided, correct the identified problems. 
    Return a short explanation and complete Python code.
    """  

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{
            "role":"user",
            "content":prompt,
        }]
    ) 

    return response.choices[0].message.content.strip()

      