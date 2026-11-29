import datetime
from pydantic import BaseModel, RootModel

class Task(BaseModel):
    task_id: int
    description: str
    status: str
    created_at: str
    updated_at: str | None = None

class TaskList(RootModel[list[Task]]):
    pass