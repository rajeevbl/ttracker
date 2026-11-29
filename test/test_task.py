from pathlib import Path
from ..task import Task, JSON_FILE_NAME
from ..time_helpers import USWEST_TZ, time_now

def test_read():
    file_name = 'non_existent.json'
    file_path = Path(file_name)
    file_path.unlink(missing_ok=True)
    assert not file_path.exists()
    
    tasks = Task.read_tasks(file_name)
    assert len(tasks) == 0
    assert file_path.exists()

    # Open again - this time, the file won't be over-written
    tasks = Task.read_tasks(file_name)
    assert len(tasks) == 0

def test_read_write():
    file_name = 'non_existent.json'
    file_path = Path(file_name)
    file_path.unlink(missing_ok=True)
    assert not file_path.exists()

    tasks = Task.read_tasks(file_name)
    assert len(tasks) == 0
    assert file_path.exists()

    new_task = Task(task_id=1, description='description', status='in-progress', created_at=time_now(USWEST_TZ))
    tasks.append(new_task)
    Task.write_tasks(tasks, file_name)

    new_tasks = Task.read_tasks(file_name)
    assert len(new_tasks) == 1
    assert new_tasks[0].get('task_id') == 1
    assert file_path.exists()