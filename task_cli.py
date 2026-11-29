import argparse
import datetime
import json
from pprint import pprint
import sys
from task import Task, TaskList
from zoneinfo import ZoneInfo

def main():
    """
    Commands
      - add <string> -> output ID
      - update <ID> <string>
      - delete <ID>
      - mark-in-progress <ID>
      - mark-done <ID>
      - list [done, todo, in-progress] -> output tasks by status (id, description, status, createdAt, updatedAt)
    """
    parser = argparse.ArgumentParser(
        prog='task_cli',
        description='Track tasks and manage to-do list')

    subparser = parser.add_subparsers()
    parser_add = subparser.add_parser('add')
    parser_add.add_argument('add_type', default=argparse.SUPPRESS)
    parser_update = subparser.add_parser('update')
    parser_update.add_argument('update_type', nargs=2, default=argparse.SUPPRESS)
    parser_delete = subparser.add_parser('delete')
    parser_delete.add_argument('delete_type', type=int, default=argparse.SUPPRESS)
    parser_mark_in_progress = subparser.add_parser('mark-in-progress')
    parser_mark_in_progress.add_argument('mark-in-progress_type', type=int, default=argparse.SUPPRESS)
    parser_mark_done = subparser.add_parser('mark-done')
    parser_mark_done.add_argument('mark-done_type', type=int, default=argparse.SUPPRESS)
    parser_list = subparser.add_parser('list')
    parser_list.add_argument('list_type', nargs='?', choices=['done', 'todo', 'in-progress'], const=None)

    if len(sys.argv) < 2:
        parser.print_help()
        exit()
    command = parser.parse_args(sys.argv[1:])
    tasks = []
    try:
        with open('tasks.json', 'x') as f:
            f.write('[]')
    except FileExistsError:
        tasks = json.load(open('tasks.json', 'r'))

    time_zone = ZoneInfo('America/Los_Angeles')

    prev_tasks_len = len(tasks)
    next_id = 0 if not tasks else (tasks[-1].get('task_id') + 1)
    has_changed = False
    match sys.argv[1]:
        case 'add':
            description = sys.argv[2]
            created_at = datetime.datetime.now(time_zone).isoformat()
            task_id = next_id
            new_task = Task(task_id=task_id, description=description, status='todo', created_at=created_at)
            next_id += 1
            tasks.append(new_task)
            print(f'Task added successfully (ID: {task_id})')
            has_changed = True

        case 'update':
            task_id = int(sys.argv[2])
            description = sys.argv[3]
            for t in tasks:
                if t.get('task_id') == task_id:
                    t['description'] = description
                    t['updated_at'] = datetime.datetime.now(time_zone).isoformat()
                    print(f'Task updated successfully (ID: {task_id})')
                    has_changed = True
                    break

        case 'delete':
            task_id = int(sys.argv[2])
            tasks[:] = (t for t in tasks if t.get('task_id') != task_id)
            has_changed |= len(tasks) != prev_tasks_len
            if has_changed:
                print(f'Task deleted successfully (ID: {task_id})')
            else:
                print(f'Task not present (ID: {task_id})')

        case 'mark-in-progress':
            task_id = int(sys.argv[2])
            status = 'in-progress'
            for t in tasks:
                if t.get('task_id') == task_id:
                    t['status'] = status
                    t['updated_at'] = datetime.datetime.now(time_zone).isoformat()
                    print(f'Task marked in progress successfully (ID: {task_id})')
                    has_changed = True
                    break
            if not has_changed:
                print(f'Task not present (ID: {task_id})')

        case 'mark-done':
            task_id = int(sys.argv[2])
            status = 'done'
            for t in tasks:
                if t.get('task_id') == task_id:
                    t['status'] = status
                    t['updated_at'] = datetime.datetime.now(time_zone).isoformat()
                    print(f'Task marked done successfully (ID: {task_id})')
                    has_changed = True
                    break
            if not has_changed:
                print(f'Task not present (ID: {task_id})')

        case 'list':
            status = str(command.list_type) if command.list_type else None
            for t in tasks:
                if not status:
                    pprint(t)
                elif t.get('status') == status:
                    pprint(t)

    if has_changed:
        list_tasks = TaskList(tasks)
        json_str = list_tasks.model_dump_json(exclude_none=True, exclude_unset=True)
        with open('tasks.json', 'w') as f:
            f.write(json_str)

if __name__ == "__main__":
    main()
