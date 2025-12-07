from task_model import Task

class TodoManager:
    def __init__(self):
        self._tasks: list[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        # Task dataclass handles title validation
        task = Task(title=title, description=description)
        # Ensure ID is unique - _task_id_counter in Task ensures this
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> list[Task]:
        return list(self._tasks) # Return a copy to prevent external modification of the internal list

    def complete_task(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                task.completed = True
                return task
        raise ValueError(f"Error: Task with ID {task_id} not found.")

    def update_task(self, task_id: int, new_title: str = None, new_description: str = None) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                if new_title is not None:
                    # Reuse Task's validation for title
                    if not new_title or new_title.isspace():
                        raise ValueError("Task title cannot be empty")
                    task.title = new_title
                if new_description is not None:
                    task.description = new_description
                return task
        raise ValueError(f"Error: Task with ID {task_id} not found.")

    def delete_task(self, task_id: int) -> Task:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                return self._tasks.pop(i)
        raise ValueError(f"Error: Task with ID {task_id} not found.")



