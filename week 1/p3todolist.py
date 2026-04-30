# ============================================
#   Syntecxhub Internship - Week 1, Project 3
#   To-Do List Manager
# ============================================

import json
import os
from datetime import datetime

# ---------- File Config ----------

DATA_FILE = "tasks.json"

# ---------- File I/O Functions ----------

def load_tasks():
    """Load tasks from JSON file. Returns empty list if file doesn't exist."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("  ⚠  Could not read tasks file. Starting fresh.")
        return []

def save_tasks(tasks):
    """Save tasks list to JSON file."""
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(tasks, f, indent=4)
    except IOError:
        print("  ❌ Error: Could not save tasks to file.")

# ---------- Task Logic Functions ----------

def create_task(title, tag=None, due_date=None):
    """Create and return a new task dictionary."""
    return {
        "id"        : None,          # assigned when added to list
        "title"     : title.strip(),
        "tag"       : tag.strip() if tag else "General",
        "due_date"  : due_date,
        "done"      : False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }

def assign_ids(tasks):
    """Re-assign sequential IDs to all tasks (keeps IDs clean after deletions)."""
    for idx, task in enumerate(tasks, start=1):
        task['id'] = idx
    return tasks

def add_task(tasks):
    """Prompt user for task details and add to the list."""
    print("\n  --- Add New Task ---")
    title = input("  Task title     : ").strip()
    if not title:
        print("  ⚠  Title cannot be empty.")
        return tasks

    tag      = input("  Tag (optional) : ").strip() or "General"
    due_date = input("  Due date (optional, e.g. 2025-12-31): ").strip() or None

    # Validate due date format if provided
    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("  ⚠  Invalid date format. Due date not saved.")
            due_date = None

    task = create_task(title, tag, due_date)
    tasks.append(task)
    tasks = assign_ids(tasks)
    save_tasks(tasks)
    print(f"\n  ✅ Task '{title}' added successfully!")
    return tasks

def view_tasks(tasks, filter_tag=None, show_done=True):
    """Display all tasks, optionally filtered by tag or completion status."""
    print("\n  --- Task List ---")

    filtered = tasks
    if filter_tag:
        filtered = [t for t in tasks if t['tag'].lower() == filter_tag.lower()]
    if not show_done:
        filtered = [t for t in filtered if not t['done']]

    if not filtered:
        print("  📭 No tasks found.")
        return

    # Group by tag for cleaner display
    tags = sorted(set(t['tag'] for t in filtered))
    for tag in tags:
        print(f"\n  🏷  [{tag}]")
        print("  " + "-" * 50)
        for t in filtered:
            if t['tag'] != tag:
                continue
            status   = "✅" if t['done'] else "⬜"
            due      = f"  📅 Due: {t['due_date']}" if t['due_date'] else ""
            created  = t.get('created_at', '')
            print(f"  {status} [{t['id']:>2}] {t['title']}{due}")
            print(f"       Created: {created}")
        print("  " + "-" * 50)

def mark_done(tasks):
    """Mark one or more tasks as completed."""
    view_tasks(tasks, show_done=False)
    if not any(not t['done'] for t in tasks):
        print("  🎉 All tasks are already completed!")
        return tasks

    raw = input("\n  Enter task ID(s) to mark done (e.g. 1 3 5): ").strip()
    ids = parse_ids(raw, tasks)

    for task in tasks:
        if task['id'] in ids:
            task['done'] = True
            print(f"  ✅ Marked done: '{task['title']}'")

    save_tasks(tasks)
    return tasks

def delete_task(tasks):
    """Delete one or more tasks by ID."""
    view_tasks(tasks)
    if not tasks:
        return tasks

    raw = input("\n  Enter task ID(s) to delete (e.g. 2 4): ").strip()
    ids = parse_ids(raw, tasks)

    removed = [t['title'] for t in tasks if t['id'] in ids]
    tasks   = [t for t in tasks if t['id'] not in ids]
    tasks   = assign_ids(tasks)
    save_tasks(tasks)

    for title in removed:
        print(f"  🗑  Deleted: '{title}'")

    if not removed:
        print("  ⚠  No matching task IDs found.")

    return tasks

def search_tasks(tasks):
    """Search tasks by keyword in title."""
    keyword = input("\n  Enter keyword to search: ").strip().lower()
    results = [t for t in tasks if keyword in t['title'].lower()]
    if results:
        view_tasks(results)
    else:
        print(f"  🔍 No tasks found matching '{keyword}'.")

def filter_by_tag(tasks):
    """Show tasks filtered by a specific tag."""
    tags = sorted(set(t['tag'] for t in tasks))
    if not tags:
        print("  📭 No tags available.")
        return
    print("\n  Available tags: " + ", ".join(tags))
    tag = input("  Enter tag to filter by: ").strip()
    view_tasks(tasks, filter_tag=tag)

def show_summary(tasks):
    """Show a quick summary of task stats."""
    total    = len(tasks)
    done     = sum(1 for t in tasks if t['done'])
    pending  = total - done
    print(f"\n  📊 Summary → Total: {total} | ✅ Done: {done} | ⬜ Pending: {pending}")

# ---------- Utility ----------

def parse_ids(raw, tasks):
    """Parse a space-separated string of IDs into a set of valid integers."""
    valid_ids = {t['id'] for t in tasks}
    ids = set()
    for part in raw.split():
        try:
            num = int(part)
            if num in valid_ids:
                ids.add(num)
            else:
                print(f"  ⚠  ID {num} not found, skipping.")
        except ValueError:
            print(f"  ⚠  '{part}' is not a valid ID, skipping.")
    return ids

# ---------- Menu ----------

def show_menu():
    """Display the main menu."""
    print("\n" + "=" * 42)
    print("        📝 TO-DO LIST MANAGER")
    print("=" * 42)
    print("  [1] Add Task")
    print("  [2] View All Tasks")
    print("  [3] Mark Task(s) as Done")
    print("  [4] Delete Task(s)")
    print("  [5] Search Tasks")
    print("  [6] Filter by Tag")
    print("  [7] Summary")
    print("  [8] Exit")
    print("=" * 42)

# ---------- Main ----------

def main():
    """Main loop for the To-Do List Manager."""
    print("\n  Welcome to the Syntecxhub To-Do List Manager!")
    tasks = load_tasks()
    tasks = assign_ids(tasks)

    actions = {
        '1': lambda: add_task(tasks),
        '2': lambda: (view_tasks(tasks), tasks)[1],
        '3': lambda: mark_done(tasks),
        '4': lambda: delete_task(tasks),
        '5': lambda: (search_tasks(tasks), tasks)[1],
        '6': lambda: (filter_by_tag(tasks), tasks)[1],
        '7': lambda: (show_summary(tasks), tasks)[1],
    }

    while True:
        show_menu()
        show_summary(tasks)
        choice = input("\n  Choose an option (1-8): ").strip()

        if choice == '8':
            print("\n  👋 Goodbye! Stay productive!\n")
            break
        elif choice in actions:
            result = actions[choice]()
            # Actions that return a modified task list update our local variable
            if isinstance(result, list):
                tasks = result
        else:
            print("\n  ⚠  Invalid choice. Please enter a number from 1 to 8.")

if __name__ == "__main__":
    main()