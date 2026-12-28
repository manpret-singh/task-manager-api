# Custom exceptions create a clear error hierarchy so callers (and later an API layer)
# can catch domain-specific failures separately from generic Python errors.
class TaskManagerError(Exception):
    """Base exception for all task manager domain errors."""


class TaskNotFoundError(TaskManagerError):
    """Raised when a task with the given ID does not exist."""


class InvalidTaskError(TaskManagerError):
    """Raised when task data fails validation."""
