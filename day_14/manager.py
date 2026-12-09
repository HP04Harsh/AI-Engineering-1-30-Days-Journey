import os
from dotenv import load_dotenv
import groq,json
from research_agent import research
from coding_agent import coding
from reviewer_agent import review
from state import create_state

load_dotenv()
client = groq.Client(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")

MAX_REVISIONS = 3     
MAX_STEPS = 12        
ALLOWED = ["research", "coding", "review", "finish"]  

def choose_worker(state):
    review_status = state["review"]["status"] if state["review"] else "none"
    prompt = f"""You are the manager agent.                     
    Your job is to decide which worker should act next.             
    Original task: {state['task']}
    Research available: {bool(state['research'])}                  
    Code available: {bool(state['code'])}                         
    Review status: {review_status}                                  
    History: {state['history']}                                     
    Revision count: {state['revision_count']} (max allowed: {MAX_REVISIONS})  
    Available workers: research, coding, review, finish        

    Rules:
    1. Choose research if research is needed and not completed.
    2. Choose coding if research is available but code is not.
    3. If review status is needs_revision, choose coding so the code can be revised.
    4. If code exists and there is no review, choose review.
    5. If previous review requested revision and new code exists, choose review again.
    6. If latest review status is approved OR revision count reached maximum, choose finish.

     Return ONLY valid JSON: {{"worker": "one of research, coding, review, finish"}}
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,                                     
        response_format={"type": "json_object"}            #
    )
    text = response.choices[0].message.content.strip()
    try:
        worker = json.loads(text).get("worker", "").lower().strip()
    except Exception:                                    
        worker = ""                                       
    if worker not in ALLOWED:                              
        if not state["research"]:                         
            worker = "research"                           
        elif not state["code"]:
            worker = "coding"                             
        elif not state["review"]:
            worker = "review"                             
        else:
            worker = "finish"                           
    return worker

def run_manager(task):                  
    state = create_state(task)          
    steps = 0                          
    while True:                        
        steps += 1                      
        if steps > MAX_STEPS:          
            print("⚠️  Max manager steps reached, stopping for safety.")
            break                      
        worker = choose_worker(state)   
        print(f"👉 Manager selected: {worker}")  

        if worker == "research":       
            state["research"] = research(state["task"]) 
            state["history"].append("research")            

        elif worker == "coding":       
            feedback = ""               
            if state["review"]:        
                feedback = state["review"].get("feedback", "")  
            if feedback:                
                state["revision_count"] += 1                
            if state["revision_count"] > MAX_REVISIONS:     
                print("⚠️  Max revisions reached, stopping for safety.")
                break                   
            state["code"] = coding(state["task"], state["research"], feedback)  
            state["history"].append("coding")               

        elif worker == "review":      
            state["review"] = review(state["task"], state["code"])  
            state["history"].append("review")              

        elif worker == "finish":       
            break           
    return state                  


