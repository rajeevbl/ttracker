import sys

from ops import Ops
from parser import init_parser
from time_helpers import time_now, USWEST_TZ
from task import Task, JSON_FILE_NAME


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
    tasks = Task.read_tasks(JSON_FILE_NAME)

    next_id = 0 if not tasks else (tasks[-1].task_id + 1)
    has_changed = False
    match sys.argv[1]:
        case 'add':
            task = Ops.add(tasks, next_id, sys.argv[2], 'todo', time_now(USWEST_TZ))
            next_id = task.task_id + 1
            has_changed = True

        case 'update':
            has_changed |= Ops.update(tasks, int(sys.argv[2]), sys.argv[3])

        case 'delete':
            has_changed |= Ops.delete(tasks, int(sys.argv[2]))

        case 'mark-in-progress':
            has_changed |= Ops.mark_in_progress(tasks, int(sys.argv[2]), 'in-progress', time_now(USWEST_TZ))

        case 'mark-done':
            has_changed |= Ops.mark_done(tasks, int(sys.argv[2]), 'done', time_now(USWEST_TZ))

        case 'list':
            Ops.list(tasks, str(command.list_type) if command.list_type else None)

    if has_changed:
        Task.write_tasks(tasks, JSON_FILE_NAME)

if __name__ == "__main__":
    main()
