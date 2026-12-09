from manager import run_manager     

def main():                             
    
    print("*" * 50)                    
    print("     INTELLIGENT MULTI-AGENT AI SYSTEM")
    print("*" * 50)
    task = input("Enter your task: ")   
    state = run_manager(task)          

    print("\n" + "=" * 50)              
    print("📋 RESEARCH RESULT:\n")     
    print(state["research"])
    print("=" * 50)
    print("💻 CODE RESULT:\n")        
    print(state["code"])
    print("=" * 50)
    print("🔍 REVIEW RESULT:")         
    if state["review"]:
        print("Status  :", state["review"].get("status"))     
        print("Feedback:", state["review"].get("feedback"))  
    print("=" * 50)

if __name__ == "__main__":
    main()                              