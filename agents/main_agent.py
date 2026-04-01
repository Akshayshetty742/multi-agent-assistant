from agents.task_agent import handle_task
from agents.calendar_agent import handle_calendar
from agents.notes_agent import handle_notes

def handle_request(user_input):
    if "task" in user_input:
        return handle_task(user_input)
    elif "schedule" in user_input or "meeting" in user_input:
        return handle_calendar(user_input)
    elif "note" in user_input:
        return handle_notes(user_input)
    else:
        return "Sorry, I didn't understand"