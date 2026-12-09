from llm import call_llm

def research(task):
    prompt = f"""You are a research agent.
    Your job is to research the following task.
    Task: {task}

    Provide important concepts, key facts, and relevant examples.
    Keep the response concise and useful for another AI agent."""

    return call_llm([{"role": "user", "content": prompt}])