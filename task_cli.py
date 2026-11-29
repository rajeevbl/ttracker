from pprint import pprint
import sys

from parser import init_parser
from time_helpers import USWEST_TZ, time_now
from task import Task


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
    parser = init_parser(prog='task_cli')

    if len(sys.argv) < 2:
        parser.print_help()
        exit()
    command = parser.parse_args(sys.argv[1:])
    tasks = Task.read_tasks()

    prev_tasks_len = len(tasks)
    next_id = 0 if not tasks else (tasks[-1].get('task_id') + 1)
    has_changed = False
    match sys.argv[1]:
        case 'add':
            description = sys.argv[2]
            created_at = time_now(USWEST_TZ)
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
                    t['updated_at'] = time_now(USWEST_TZ)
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
                    t['updated_at'] = time_now(USWEST_TZ)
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
                    t['updated_at'] = time_now(USWEST_TZ)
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
        Task.write_tasks(tasks)

if __name__ == "__main__":
    main()
