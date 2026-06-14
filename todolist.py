import os
import json

# ---------------------------
# File setup
# ---------------------------
path = os.path.dirname(os.path.abspath(__file__))
json_file = os.path.join(path, "report.json")


# ---------------------------
# Load / Save
# ---------------------------
def load_report():
    if not os.path.exists(json_file):
        return []
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_report(report):
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)


report = load_report()


# ---------------------------
# Show tasks
# ---------------------------
def show_tasks():
    if not report:
        print("\nNo tasks found.")
        return

    print("\nYour tasks:")
    for i, task in enumerate(report, 1):
        status = "✓" if task["done"] else "✗"
        print(f"{i}. {task['task']} [{status}]")


# ---------------------------
# Add tasks
# ---------------------------
def add_task():
    try:
        count = int(input("How many tasks do you want to add? "))
    except ValueError:
        print("You must enter a number.")
        return

    for _ in range(count):
        task_name = input("Enter task: ")
        report.append({
            "task": task_name,
            "done": False
        })

    save_report(report)
    print("Tasks added successfully.")


# ---------------------------
# Remove task (by index)
# ---------------------------
def remove_task():
    show_tasks()

    try:
        idx = int(input("\nEnter task number to remove: ")) - 1
        removed = report.pop(idx)
        save_report(report)
        print(f"Deleted task: {removed['task']}")
    except (ValueError, IndexError):
        print("Invalid task number.")


# ---------------------------
# Mark task as done
# ---------------------------
def mark_done():
    show_tasks()

    try:
        idx = int(input("\nEnter task number done: ")) - 1
        report[idx]["done"] = True
        save_report(report)
        print("Task marked as done.")
    except (ValueError, IndexError):
        print("Invalid task number.")


# ---------------------------
# Main menu
# ---------------------------
def app():
    while True:
        print("\n--- TODO MENU ---")
        print("1. Add task")
        print("2. Show tasks")
        print("3. Remove task")
        print("4. Mark task as done")
        print("5. Exit")

        try:
            choice = int(input("Choose option: "))
        except ValueError:
            print("Please enter a number.")
            continue

        if choice == 1:
            add_task()
        elif choice == 2:
            show_tasks()
        elif choice == 3:
            remove_task()
        elif choice == 4:
            mark_done()
        elif choice == 5:
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


# ---------------------------
# Start program
# ---------------------------
if __name__ == "__main__":
    start = input("Open todo app? (yes/no): ").lower()

    if start == "yes":
        app()
    else:
        print("Thanks for using the app.")