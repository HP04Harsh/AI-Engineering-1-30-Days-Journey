from crew import get_sequential_crew

def main():

    user_topic = input("\nEnter the topic for AI agents: ").strip()
    if not user_topic:
        user_topic = "Autonomous AI Agent Loop" 

    print(f"\n--- Starting Crew for Topic: '{user_topic}' ---\n")
    
  
    crew = get_sequential_crew()
    
   
    result = crew.kickoff(inputs={"topic": user_topic})

    print("\n" + "="*50)
    print("FINAL WORKFLOW OUTPUT:")
    print(result)
    print("="*50)

if __name__ == "__main__":
    main()