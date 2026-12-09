from crewai import Crew, Process
from agents import researcher, coder, reviewer
from tasks import research_task, coding_task, review_task
from llm import llm

def get_sequential_crew():
    return Crew(
        agents=[researcher, coder, reviewer],
        tasks=[research_task, coding_task, review_task],
        process=Process.sequential,
        verbose=True
    )

def get_hierarchical_crew():
    return Crew(
        agents=[researcher, coder, reviewer],
        tasks=[research_task, coding_task, review_task],
        process=Process.hierarchical,
        manager_llm=llm,  
        verbose=True
    )