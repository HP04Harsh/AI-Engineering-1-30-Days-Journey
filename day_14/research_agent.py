import os
from dotenv import load_dotenv
import groq

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def research(task):
    prompt = f"""You are a research agent.      
    Your job is to research the following task.       
    Task: {task}                                      
    Provide important concepts, key facts, and relevant examples.  
    Keep the response concise and useful for another AI agent.     
    """  

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{
            "role":"user",
            "content":prompt
        }]
    ) 

    return response.choices[0].message.content.strip()

      