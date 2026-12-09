from crewai import Task
from agents import researcher, coder, reviewer


research_task = Task(
    description="Research the topic: '{topic}'. Explain key concepts and use the Get Current Time tool to include the current timestamp.",
    expected_output="A concise technical summary of '{topic}' with timestamp.",
    agent=researcher
)


coding_task = Task(
    description="Using the researcher's summary about '{topic}', write a clean Python code example demonstrating it.",
    expected_output="Clean, runnable Python code with brief comments.",
    agent=coder,
    context=[research_task]
)


review_task = Task(
    description="Review the Python code generated for '{topic}'. Identify issues and give the final approved version.",
    expected_output="A short code review summary and the final polished code.",
    agent=reviewer,
    context=[coding_task]
)