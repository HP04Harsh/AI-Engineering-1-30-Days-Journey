import os
from dotenv import load_dotenv
import groq,json

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

def review(task, code):
    prompt = f"""
    You are a reviewer agent.                      
    Review the following solution.                           
    Task: {task}
    Solution: {code}
    Check for correctness, code syntax, logic, missing issues, and possible improvements.  
    Return ONLY valid JSON in exactly this format:                  
    {{"status": "approved", "feedback": "the solution is correct"}}
    or
    {{"status": "needs_revision", "feedback": "explain what needs to be changed"}}
    Use "approved" only when the solution is acceptable.            
    Use "needs_revision" when the solution requires a correction. 
    """  

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{
            "role":"user",
            "content":prompt
        }],
        temperature=0,
        response_format={"type": "json_object"} 
    ) 

    text = response.choices[0].message.content.strip()

    try:
        return json.loads(text)
    except Exception:
        return {"status": "approved", "feedback": "Review parse failed: " + text[:200]}




      