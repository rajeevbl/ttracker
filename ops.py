from typing import List
from pprint import pprint

from task import Task
from time_helpers import time_now, USWEST_TZ

class Ops:
    @staticmethod
    def add(tasks: List[Task], next_id: int, description: str, status: str, created_at: str) -> Task:
        task_id = next_id
        new_task = Task(task_id=task_id, description=description, status=status, created_at=created_at)
        next_id += 1
        tasks.append(new_task)
        print(f'Task added successfully (ID: {task_id})')
        return new_task

    @staticmethod
    def update(tasks: List[Task], task_id: int, description: str) -> bool:
        for t in tasks:
            if t.task_id == task_id:
                t.description = description
                t.updated_at = time_now(USWEST_TZ)
                print(f'Task updated successfully (ID: {task_id})')
                return True
        print(f'Task not present (ID: {task_id})')
        return False

    @staticmethod
    def delete(tasks: List[Task], task_id: int) -> bool:
        prev_tasks_len = len(tasks)
        tasks[:] = (t for t in tasks if t.task_id != task_id)
        has_changed = len(tasks) != prev_tasks_len
        if has_changed:
            print(f'Task deleted successfully (ID: {task_id})')
        else:
            print(f'Task not present (ID: {task_id})')
        return has_changed

    @staticmethod
    def mark_in_progress(tasks: List[Task], task_id: int, status: str, updated_at: str) -> bool:
        for t in tasks:
            if t.task_id == task_id:
                t.status = status
                t.updated_at = updated_at
                print(f'Task marked in progress successfully (ID: {task_id})')
                return True
        print(f'Task not present (ID: {task_id})')
        return False

    @staticmethod
    def mark_done(tasks: List[Task], task_id: int, status: str, updated_at: str) -> bool:
        for t in tasks:
            if t.task_id == task_id:
                t.status = status
                t.updated_at = updated_at
                print(f'Task marked done successfully (ID: {task_id})')
                return True
        print(f'Task not present (ID: {task_id})')
        return False

    @staticmethod
    def list(tasks: List[Task], status: str | None) -> int:
        count = 0
        for t in tasks:
            if not status:
                pprint(t)
                count += 1
            elif t.status == status:
                pprint(t)
                count += 1
        return count