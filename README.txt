This solves https://roadmap.sh/projects/task-tracker
 - configuration
    - venv
    - requirements.txt
 - source (at top level)
    - task_cli.py - main driver that parses command line arguments and performs the operations
    - ops.py - implementation for each of the operations
    - parser.py - argparse based parser configuration
    - task.py - Pydantic model definition for Task/TaskList. This enables read from / write to JSON
    - time_helpers.py - Default timezone (America/Los_Angeles) and ISO format
 - test
    - test_ops.py - maps to ops.py and tests the operations.
                    It executes and verifies sequences of operations listed in TESTS. 
    - test_parse.py - maps to parser.py and tests argparse parsing
    - test_task.py - maps to task.py and tests read from / write to JSON

Please run using the venv as below
python3 -m venv .venv

Required libraries may be installed with
python3 -m pip install -r requirements.txt

To run unit tests, use
python3 -m pytest

Usage illustration below

1. Session 1 - adds, updates, marks, deletes and lists
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py add jjjjjjjjjjjjjj              
Task added successfully (ID: 0)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list                            
Task(task_id=0, description='jjjjjjjjjjjjjj', status='todo', created_at='2026-11-29T16:37:21.586128-08:00', updated_at=None)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list todo
Task(task_id=0, description='jjjjjjjjjjjjjj', status='todo', created_at='2026-11-29T16:37:21.586128-08:00', updated_at=None)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list done
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py mark-done 0                     
Task marked done successfully (ID: 0)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list done  
Task(task_id=0, description='jjjjjjjjjjjjjj', status='done', created_at='2026-11-29T16:37:21.586128-08:00', updated_at='2026-11-29T16:37:57.377153-08:00')
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list todo  
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list     
Task(task_id=0, description='jjjjjjjjjjjjjj', status='done', created_at='2026-11-29T16:37:21.586128-08:00', updated_at='2026-11-29T16:37:57.377153-08:00')
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py mark-in-progress 0
Task marked in progress successfully (ID: 0)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list              
Task(task_id=0, description='jjjjjjjjjjjjjj', status='in-progress', created_at='2026-11-29T16:37:21.586128-08:00', updated_at='2026-11-29T16:38:21.925930-08:00')
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list todo         
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list in-progress
Task(task_id=0, description='jjjjjjjjjjjjjj', status='in-progress', created_at='2026-11-29T16:37:21.586128-08:00', updated_at='2026-11-29T16:38:21.925930-08:00')
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list            
Task(task_id=0, description='jjjjjjjjjjjjjj', status='in-progress', created_at='2026-11-29T16:37:21.586128-08:00', updated_at='2026-11-29T16:38:21.925930-08:00')
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py delete 0          
Task deleted successfully (ID: 0)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list    
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py add jjjjjjjjjjjjjjddfdfd
Task added successfully (ID: 0)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py update 0 dkljldddd              
Task updated successfully (ID: 0)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list                    
Task(task_id=0, description='dkljldddd', status='todo', created_at='2026-11-29T16:39:15.429817-08:00', updated_at='2026-11-29T16:39:28.135947-08:00')

2. Session 2 - adds, lists and deletes
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py add dkljldddd           
Task added successfully (ID: 0)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list         
Task(task_id=0, description='dkljldddd', status='todo', created_at='2026-11-29T16:49:57.489542-08:00', updated_at=None)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py add dkljldddd-another
Task added successfully (ID: 1)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list                 
Task(task_id=0, description='dkljldddd', status='todo', created_at='2026-11-29T16:49:57.489542-08:00', updated_at=None)
Task(task_id=1, description='dkljldddd-another', status='todo', created_at='2026-11-29T16:50:43.920623-08:00', updated_at=None)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py add dkljldddd-one-more
Task added successfully (ID: 2)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list                  
Task(task_id=0, description='dkljldddd', status='todo', created_at='2026-11-29T16:49:57.489542-08:00', updated_at=None)
Task(task_id=1, description='dkljldddd-another', status='todo', created_at='2026-11-29T16:50:43.920623-08:00', updated_at=None)
Task(task_id=2, description='dkljldddd-one-more', status='todo', created_at='2026-11-29T16:50:56.466016-08:00', updated_at=None)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py delete 1
Task deleted successfully (ID: 1)
(.venv) PS C:\Users\rajee\code\ttracker> python3 task_cli.py list    
Task(task_id=0, description='dkljldddd', status='todo', created_at='2026-11-29T16:49:57.489542-08:00', updated_at=None)
Task(task_id=2, description='dkljldddd-one-more', status='todo', created_at='2026-11-29T16:50:56.466016-08:00', updated_at=None)