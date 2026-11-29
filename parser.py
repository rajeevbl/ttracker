import argparse
from pprint import pprint

COMMAND_NAMES = ['add', 'update', 'delete', 'mark-in-progress', 'mark-done', 'list']
LIST_OPTIONS = ['done', 'todo', 'in-progress']

def init_parser(prog=str, exit_on_error=True) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=prog,
        description='Track tasks and manage to-do list',
        exit_on_error=exit_on_error)

    subparser = parser.add_subparsers()
    parser_add = subparser.add_parser('add', exit_on_error=exit_on_error)
    parser_add.add_argument('add_type', default=argparse.SUPPRESS)
    parser_update = subparser.add_parser('update', exit_on_error=exit_on_error)
    parser_update.add_argument('update_type', nargs=2, default=argparse.SUPPRESS)
    parser_delete = subparser.add_parser('delete', exit_on_error=exit_on_error)
    parser_delete.add_argument('delete_type', type=int, default=argparse.SUPPRESS)
    parser_mark_in_progress = subparser.add_parser('mark-in-progress', exit_on_error=exit_on_error)
    parser_mark_in_progress.add_argument('mark-in-progress_type', type=int, default=argparse.SUPPRESS)
    parser_mark_done = subparser.add_parser('mark-done', exit_on_error=exit_on_error)
    parser_mark_done.add_argument('mark-done_type', type=int, default=argparse.SUPPRESS)
    parser_list = subparser.add_parser('list', exit_on_error=exit_on_error)
    parser_list.add_argument('list_type', nargs='?', choices=LIST_OPTIONS, const=None)
    return parser