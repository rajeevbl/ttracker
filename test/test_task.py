from pathlib import Path
from task import Task
from time_helpers import time_now, USWEST_TZ

TEST_FILE_NAME = 'non_existent.json'
TEST_FILE_PATH = Path(TEST_FILE_NAME)

def test_read():
    TEST_FILE_PATH.unlink(missing_ok=True)
    assert not TEST_FILE_PATH.exists()
    
    tasks = Task.read_tasks(TEST_FILE_NAME)
    assert len(tasks) == 0
    assert TEST_FILE_PATH.exists()

    # Open again - this time, the file won't be over-written
    tasks = Task.read_tasks(TEST_FILE_NAME)
    assert len(tasks) == 0

def test_read_write():
    TEST_FILE_PATH.unlink(missing_ok=True)
    assert not TEST_FILE_PATH.exists()

    tasks = Task.read_tasks(TEST_FILE_NAME)
    assert len(tasks) == 0
    assert TEST_FILE_PATH.exists()

    new_task = Task(task_id=1, description='description', status='in-progress', created_at=time_now(USWEST_TZ))
    tasks.append(new_task)
    Task.write_tasks(tasks, TEST_FILE_NAME)

    new_tasks = Task.read_tasks(TEST_FILE_NAME)
    assert len(new_tasks) == 1
    assert new_tasks[0].task_id == 1
    assert TEST_FILE_PATH.exists()