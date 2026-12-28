from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models import TaskStatus


# Create schema accepts only client-supplied fields needed to create a task,
# preventing clients from spoofing server-managed fields like id or created_at.
class TaskCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(..., min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)


# Update schema makes every field optional to support partial updates (PATCH),
# while still validating any fields the client chooses to send.
class TaskUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    status: TaskStatus | None = None


# Response schema defines the exact public contract returned by the API,
# decoupling internal storage models from serialized JSON output.
class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    status: TaskStatus
    created_at: datetime
