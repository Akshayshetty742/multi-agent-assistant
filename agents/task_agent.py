tasks = []

def handle_task(user_input):
    if "add" in user_input:
        tasks.append(user_input)
        return "Task added!"
    elif "view" in user_input:
        return tasks
    return "Task command not recognized"