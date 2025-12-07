from dataclasses import dataclass, field
import itertools

_task_id_counter = itertools.count(1)

@dataclass(eq=True)
class Task:
    title: str
    description: str = ""
    completed: bool = False
    id: int = field(default=None, compare=True) # Change init=False to default=None

    def __post_init__(self):
        if not self.title or self.title.isspace():
            raise ValueError("Task title cannot be empty")
        if self.id is None: # Now self.id will be None if not provided
            self.id = next(_task_id_counter)
