
from typing import List, Dict, Any, Callable, Tuple
import inspect

from ops import Ops
from task import Task
from time_helpers import time_now, USWEST_TZ


def run_tuples(tuples: Tuple[Dict[str: Any], Callable, Any], tasks: List[Task], next_id: int):
    for params, fn, expected in tuples:
        sig = inspect.signature(fn)
        valid_params = {k: v for k, v in params.items() if k in sig.parameters}
        if fn == Ops.add:
            prev_len = len(tasks)
            valid_params['created_at'] = time_now(USWEST_TZ)
            task = fn(**valid_params, tasks=tasks, next_id=next_id)
            next_id = task.task_id + 1
            assert task.task_id == expected
            assert task.updated_at is None
            assert len(tasks) == (prev_len + 1)
        elif fn == Ops.list:
            num_tasks = fn(**valid_params, tasks=tasks)
            assert num_tasks == expected
        else:
            has_changed = fn(**valid_params, tasks=tasks)
            assert has_changed == expected

TESTS = [
    ([({'description': 'first', 'status': 'todo', 'created_at': None}, Ops.add, 0)
      ], [], 0),
    ([({'description': 'first', 'status': 'todo', 'created_at': None}, Ops.add, 1)
      ], [], 1),
    ([({'description': 'first', 'status': 'todo', 'created_at': None}, Ops.add, 1),
      ({'task_id': 1, 'description': 'second', 'status': 'todo', 'created_at': None}, Ops.update, True),
      ({'status': None}, Ops.list, 1),
      ({'status': 'todo'}, Ops.list, 1),
      ({'status': 'in-progress'}, Ops.list, 0),
      ({'status': 'done'}, Ops.list, 0)
      ], [], 1),
    ([({'description': 'first', 'status': 'todo', 'created_at': None}, Ops.add, 10),
      ({'status': None}, Ops.list, 1),
      ({'task_id': 10, 'status': 'done', 'updated_at': time_now(USWEST_TZ)}, Ops.mark_done, True),
      ({'status': None}, Ops.list, 1),
      ({'status': 'done'}, Ops.list, 1),
      ({'status': 'todo'}, Ops.list, 0),
      ({'description': 'second', 'status': 'todo'}, Ops.add, 11),
      ({'task_id': 1}, Ops.delete, False),
      ({'status': None}, Ops.list, 2),
      ({'status': 'done'}, Ops.list, 1),
      ({'status': 'todo'}, Ops.list, 1),
      ({'task_id': 11, 'status': 'in-progress', 'updated_at': time_now(USWEST_TZ)}, Ops.mark_in_progress, True),
      ({'task_id': 10}, Ops.delete, True),
      ({'status': None}, Ops.list, 1),
      ({'status': 'done'}, Ops.list, 0),
      ({'status': 'todo'}, Ops.list, 0),
      ({'status': 'in-progress'}, Ops.list, 1),
      ], [], 10),
]

def test_all():
    for test in TESTS:
        tuples, tasks, next_id = test
        run_tuples(tuples, tasks, next_id)