from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions import InvalidTaskError, TaskNotFoundError
from app.routers.tasks import router as tasks_router

app = FastAPI(title="Task Manager API", version="0.1.0")


# Global exception handlers keep routers clean by translating domain errors
# into consistent HTTP error responses in one central place.
@app.exception_handler(TaskNotFoundError)
async def task_not_found_handler(
    request: Request, exc: TaskNotFoundError
) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


@app.exception_handler(InvalidTaskError)
async def invalid_task_handler(
    request: Request, exc: InvalidTaskError
) -> JSONResponse:
    return JSONResponse(status_code=400, content={"detail": str(exc)})


# Lightweight liveness check used by load balancers and monitoring tools
@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


# Register task CRUD routes under /tasks
app.include_router(tasks_router)
