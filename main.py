from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS (important for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

tasks = []
notes = []
events = []

@app.get("/data")
def get_data():
    return {
        "tasks": tasks,
        "notes": notes,
        "events": events
    }

@app.get("/query")
def query(user_input: str):
    user_input = user_input.lower()

    if "add task" in user_input:
        task = user_input.replace("add task", "").strip()
        if task:
            tasks.append(task)
            return {"response": "Task added"}

    elif "add note" in user_input:
        note = user_input.replace("add note", "").strip()
        if note:
            notes.append(note)
            return {"response": "Note added"}

    elif "add event" in user_input:
        event = user_input.replace("add event", "").strip()
        if event:
            events.append(event)
            return {"response": "Event added"}
        
    elif "show tasks" in user_input:
                return {"response": ", ".join(tasks) if tasks else "No tasks"}

    elif "show notes" in user_input:
        return {"response": ", ".join(notes) if notes else "No notes"}

    elif "show events" in user_input:
        return {"response": ", ".join(events) if events else "No events"}   

    return {"response": "Sorry, I didn't understand"}

@app.delete("/delete-task")
def delete_task(index: int):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return {"message": "deleted"}

@app.delete("/delete-note")
def delete_note(index: int):
    if 0 <= index < len(notes):
        notes.pop(index)
    return {"message": "deleted"}

@app.delete("/delete-event")
def delete_event(index: int):
    if 0 <= index < len(events):
        events.pop(index)
    return {"message": "deleted"}