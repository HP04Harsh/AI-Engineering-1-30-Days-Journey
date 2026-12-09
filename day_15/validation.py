def validate_task(task):
    if not task or not task.strip():
        raise ValueError("Task cannot be empty!")
    
    task_clean = task.strip()
    if len(task_clean) > 5000:
        raise ValueError("Task is too long! (Max 5000 characters allowed)")
        
    return task_clean