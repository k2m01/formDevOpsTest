from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

tasks = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Task(BaseModel):
    title: str
    description: str 

@app.get("/")

def root():
    return{"message": "API DevTrack!"}

@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Tâche ajoutée", "task": task}

@app.get("/tasks")
def get_tasks():
    return  tasks