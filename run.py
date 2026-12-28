from app.exceptions import TaskNotFoundError
from app.manager import TaskManager
from app.models import TaskStatus


def main() -> None:
    manager = TaskManager()

    # 1. Create 2 tasks and print them
    task1 = manager.create_task("Set up project", "Initialize repo and virtual env")
    task2 = manager.create_task("Build TaskManager", "Implement in-memory CRUD methods")
    print("Created tasks:")
    print(task1)
    print(task2)

    # 2. Update one task's status to DONE
    manager.update_task_status(task1.id, TaskStatus.DONE)

    # 3. List only DONE tasks
    done_tasks = manager.list_tasks(status=TaskStatus.DONE)
    print("\nDONE tasks:")
    for task in done_tasks:
        print(task)

    # 4. Verify TaskNotFoundError is raised for a missing ID
    print("\nFetching non-existent task (ID 999):")
    try:
        manager.get_task(999)
    except TaskNotFoundError as exc:
        print(f"Caught expected error: {exc}")


if __name__ == "__main__":
    main()
