todo = []

def add_task(task):
    if task in todo:
        print(f"⚠️  '{task}' already exists.")
        return
    todo.append(task)
    print(f"➕ Added: {task}")

def remove_task(task):
    if task in todo:
        todo.remove(task)
        print(f"🗑️  Removed: {task}")
    else:
        print(f"❌ Not found: {task}")

def show_tasks():
    if not todo:
        print("📭 No tasks.")
        return
    print("📋 Current tasks:")
    for i, t in enumerate(todo, 1):
        print(f"  {i}. {t}")

# --- Test ---
for t in ["Buy groceries", "Pay bills", "Call mom", "Finish report", "Gym"]:
    add_task(t)

remove_task("Pay bills")
remove_task("Gym")

show_tasks()