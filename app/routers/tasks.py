from fastapi import APIRouter, status as http_status

from app.manager import TaskManager
from app.models import TaskStatus
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"])

# Temporary in-memory store shared across requests until a database is added
manager = TaskManager()


# 201 Created signals that a new resource was successfully created
@router.post("", response_model=TaskResponse, status_code=http_status.HTTP_201_CREATED)
def create_task(payload: TaskCreate) -> TaskResponse:
    return manager.create_task(title=payload.title, description=payload.description)


# `status` is not in the URL path, so FastAPI treats it as an optional query param (?status=done)
# 200 OK is the standard status for returning a collection
@router.get("", response_model=list[TaskResponse], status_code=http_status.HTTP_200_OK)
def list_tasks(status: TaskStatus | None = None) -> list[TaskResponse]:
    return manager.list_tasks(status=status)


# `{task_id}` is a path param identifying a specific resource; FastAPI validates it as an int
@router.get("/{task_id}", response_model=TaskResponse, status_code=http_status.HTTP_200_OK)
def get_task(task_id: int) -> TaskResponse:
    return manager.get_task(task_id)


# PATCH applies partial updates; exclude_unset=True passes only fields the client actually sent
@router.patch("/{task_id}", response_model=TaskResponse, status_code=http_status.HTTP_200_OK)
def update_task(task_id: int, payload: TaskUpdate) -> TaskResponse:
    updates = payload.model_dump(exclude_unset=True)
    return manager.update_task(task_id, **updates)


# 204 No Content signals successful deletion with an empty response body
@router.delete("/{task_id}", status_code=http_status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int) -> None:
    manager.delete_task(task_id)
