import json
from typing import List
from pydantic import BaseModel, RootModel

JSON_FILE_NAME = 'tasks.json'

class Task(BaseModel):
    task_id: int
    description: str
    status: str
    created_at: str
    updated_at: str | None = None

    @staticmethod
    def read_tasks(file_name: str = JSON_FILE_NAME) -> List[Task]:
        tasks = []
        try:
            with open(file_name, 'x') as f:
                f.write('[]')
        except FileExistsError:
            tasks = json.load(open(file_name, 'r'))
        return tasks

    @staticmethod
    def write_tasks(tasks: List[Task], file_name: str = JSON_FILE_NAME):
        list_tasks = TaskList(tasks)
        json_str = list_tasks.model_dump_json(exclude_none=True, exclude_unset=True)
        with open(file_name, 'w') as f:
            f.write(json_str)

class TaskList(RootModel[list[Task]]):
    pass