from todo_manager import TodoManager
from task_model import Task

def print_help():
    print("\n--- To-Do CLI Help ---")
    print("add <title> [description] - Add a new task")
    print("list - List all tasks")
    print("complete <id> - Mark a task as complete")
    print("update <id> [new_title] [new_description] - Update a task")
    print("delete <id> - Delete a task")
    print("help - Show this help message")
    print("exit - Exit the application")
    print("----------------------\n")

def run_cli():
    manager = TodoManager()
    print("Welcome to the To-Do CLI!")
    print_help()

    while True:
        try:
            command_line = input("> ").strip()
            if not command_line:
                continue

            parts = command_line.split(maxsplit=2) # Split into command, id (if any), and remaining args
            command = parts[0].lower()
            args = parts[1:] if len(parts) > 1 else []

            if command == "add":
                if len(args) == 0:
                    print("Usage: add <title> [description]")
                    continue
                title = args[0]
                description = args[1] if len(args) > 1 else ""
                task = manager.add_task(title, description)
                print(f"Task added: ID {task.id}, Title: '{task.title}'")

            elif command == "list":
                tasks = manager.get_all_tasks()
                if not tasks:
                    print("No tasks found.")
                else:
                    print("\n--- Current Tasks ---")
                    for task in tasks:
                        status = "[x]" if task.completed else "[ ]"
                        desc = f" ({task.description})" if task.description else ""
                        print(f"{status} ID: {task.id}, Title: '{task.title}'{desc}")
                    print("---------------------\n")

            elif command == "complete":
                if len(args) == 0:
                    print("Usage: complete <id>")
                    continue
                try:
                    task_id = int(args[0])
                    task = manager.complete_task(task_id)
                    print(f"Task ID {task.id} marked as complete.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif command == "update":
                if len(args) < 2:
                    print("Usage: update <id> [new_title] [new_description]")
                    print("       Provide at least one of new_title or new_description.")
                    continue
                try:
                    task_id = int(args[0])
                    new_title = args[1] if len(args) > 1 else None
                    new_description = args[2] if len(args) > 2 else None
                    
                    if new_title is None and new_description is None:
                        print("Usage: update <id> [new_title] [new_description]")
                        print("       Provide at least one of new_title or new_description.")
                        continue

                    task = manager.update_task(task_id, new_title=new_title, new_description=new_description)
                    print(f"Task ID {task.id} updated. New Title: '{task.title}', New Description: '{task.description}'")
                except ValueError as e:
                    print(f"Error: {e}")
                except IndexError: # For cases like `update 1` without title/desc
                    print("Usage: update <id> [new_title] [new_description]")
                    print("       Provide at least one of new_title or new_description.")

            elif command == "delete":
                if len(args) == 0:
                    print("Usage: delete <id>")
                    continue
                try:
                    task_id = int(args[0])
                    task = manager.delete_task(task_id)
                    print(f"Task ID {task.id} deleted. Title: '{task.title}'")
                except ValueError as e:
                    print(f"Error: {e}")

            elif command == "help":
                print_help()

            elif command == "exit":
                print("Exiting To-Do CLI. Goodbye!")
                break

            else:
                print(f"Unknown command: '{command}'. Type 'help' for available commands.")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    run_cli()
