import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Hero Todo API")

# 1. Data Structure (Schema)
class Todo(BaseModel):
    id: int
    task: str
    completed: bool = False

# 2. In-Memory Database (List)
todos_db: List[Todo] = [
    Todo(id=1, task="Learn FastAPI Basics", completed=False),
    Todo(id=2, task="Build a Todo App", completed=False)
]

# --- ROUTES ---

# GET: Fetch all todos
@app.get("/todos", response_model=List[Todo])
def get_all_todos():
    return todos_db

# POST: Create a new todo
@app.post("/todos", response_model=Todo, status_code=201)
def create_todo(todo: Todo):
    # Check if ID already exists
    for item in todos_db:
        if item.id == todo.id:
            raise HTTPException(status_code=400, detail="Todo with this ID already exists.")
    todos_db.append(todo)
    return todo

# PUT: Update an existing todo (Mark completed or change text)
@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, updated_todo: Todo):
    for index, item in enumerate(todos_db):
        if item.id == todo_id:
            todos_db[index] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo not found")

# DELETE: Remove a todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, item in enumerate(todos_db):
        if item.id == todo_id:
            todos_db.pop(index)
            return {"message": f"Todo with ID {todo_id} deleted successfully."}
    raise HTTPException(status_code=404, detail="Todo not found")