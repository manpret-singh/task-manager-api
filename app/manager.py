from app.exceptions import TaskNotFoundError
from app.models import Task, TaskStatus


class TaskManager:
    def __init__(self) -> None:
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def create_task(self, title: str, description: str = "") -> Task:
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        try:
            return self._tasks[task_id]
        except KeyError as exc:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.") from exc

    def list_tasks(self, status: TaskStatus | None = None) -> list[Task]:
        tasks = self._tasks.values()
        if status is None:
            return list(tasks)
        return [task for task in tasks if task.status == status]

    def update_task_status(self, task_id: int, status: TaskStatus) -> Task:
        task = self.get_task(task_id)
        task.status = status
        return task

    def delete_task(self, task_id: int) -> None:
        if self._tasks.pop(task_id, None) is None:
            raise TaskNotFoundError(f"Task with ID {task_id} not found.")
