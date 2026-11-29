import pytest
from argparse import ArgumentError
from ..parser import init_parser, COMMAND_NAMES, LIST_OPTIONS

def test_non_command_name():
    parser = init_parser(exit_on_error=False)
    non_command_name = 'aldkj'
    assert non_command_name not in COMMAND_NAMES
    with pytest.raises(ArgumentError) as e:
        parser.parse_args([non_command_name])

def test_single_argument_methods():
    parser = init_parser(exit_on_error=False)
    command_tuples = [('add', 'description'), ('delete', '10'), ('mark-in-progress', '10'), ('mark-done', '10')]
    for command_name, arg in command_tuples:
        with pytest.raises(ArgumentError) as e:
            parser.parse_args([command_name])
        result = parser.parse_args([command_name, arg])
        result is not None
        with pytest.raises(ArgumentError) as e:
            parser.parse_args([command_name, arg, 'unexpected'])

def test_update():
    parser = init_parser(exit_on_error=False)
    with pytest.raises(ArgumentError) as e:
        parser.parse_args(['update'])
    with pytest.raises(ArgumentError) as e:
        parser.parse_args(['update', '20'])
    result = parser.parse_args(['update', '20', 'description'])
    result is not None
    with pytest.raises(ArgumentError) as e:
        parser.parse_args(['update', '20', 'description', 'unexpected'])

def test_list():
    parser = init_parser(exit_on_error=False)
    list_command = parser.parse_args(['list'])
    assert list_command.list_type is None
    for status in LIST_OPTIONS:
        list_status_command = parser.parse_args(['list', status])
        assert list_status_command.list_type == status
