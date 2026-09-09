from mcp.server.mcpserver import MCPServer
from typing import Dict, Any, List

# Initialize Server
mcp = MCPServer("Task Assistant Server", version="1.0.0")

# In-Memory Storage
tasks_db: List[Dict[str, Any]] = []
task_counter = 1

# TOOL 1: Add Task
@mcp.tool()
def add_task(title: str, priority: str = "Medium") -> str:
    """Adds a new task to the task list with a given title and priority level."""
    global task_counter
    
    # Input Validation
    if not title or not str(title).strip():
        return "Error: Task title cannot be empty or blank."
    
    valid_priorities = ["low", "medium", "high"]
    priority_clean = str(priority).capitalize()
    if priority_clean.lower() not in valid_priorities:
        return f"Error: Invalid priority '{priority}'. Allowed values are: Low, Medium, High."

    task = {
        "id": task_counter,
        "title": str(title).strip(),
        "priority": priority_clean,
        "completed": False
    }
    tasks_db.append(task)
    task_counter += 1
    return f"Task #{task['id']} '{task['title']}' created successfully!"


# TOOL 2: List Tasks
@mcp.tool()
def list_tasks() -> str:
    """Retrieves all pending and completed tasks currently stored."""
    if not tasks_db:
        return "No tasks found in memory."

    result = ["Current Tasks:"]
    for t in tasks_db:
        status = "✓ Done" if t["completed"] else "☐ Pending"
        result.append(f"ID {t['id']} | [{status}] {t['title']} (Priority: {t['priority']})")
    
    return "\n".join(result)


# TOOL 3: Complete Task
@mcp.tool()
def complete_task(task_id: int) -> str:
    """Marks a task as completed using its unique numeric task ID."""
    try:
        task_id_int = int(task_id)
    except (ValueError, TypeError):
        return "Error: Task ID must be a valid integer."

    for task in tasks_db:
        if task["id"] == task_id_int:
            if task["completed"]:
                return f"Task #{task_id_int} is already marked as completed."
            task["completed"] = True
            return f"Task #{task_id_int} marked as completed!"
            
    return f"Error: Task with ID {task_id_int} not found."


# TOOL 4: Delete Task
@mcp.tool()
def delete_task(task_id: int) -> str:
    """Removes a task permanently from the list using its task ID."""
    global tasks_db
    try:
        task_id_int = int(task_id)
    except (ValueError, TypeError):
        return "Error: Task ID must be a valid integer."

    for index, task in enumerate(tasks_db):
        if task["id"] == task_id_int:
            removed = tasks_db.pop(index)
            return f"Task #{task_id_int} '{removed['title']}' deleted successfully!"
            
    return f"Error: Task with ID {task_id_int} not found."


# TOOL 5: Productivity Summary
@mcp.tool()
def get_productivity_summary() -> str:
    """Calculates summary statistics of completed vs pending tasks."""
    if not tasks_db:
        return "No tasks to summarize."

    total = len(tasks_db)
    completed = sum(1 for t in tasks_db if t["completed"])
    pending = total - completed
    percentage = (completed / total) * 100

    return (
        f"--- Productivity Summary ---\n"
        f"Total Tasks: {total}\n"
        f"Completed: {completed}\n"
        f"Pending: {pending}\n"
        f"Completion Rate: {percentage:.1f}%"
    )

if __name__ == "__main__":
    mcp.run()