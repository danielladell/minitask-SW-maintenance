import pytest
from minitask import add_task, count_tasks, remove_task


def test_add_task_stores_title():
    tasks = []
    add_task(tasks, "Read chapter 1")

    assert tasks == ["Read chapter 1"]


def test_count_tasks_returns_number():
    tasks = ["Read", "Practice"]

    assert count_tasks(tasks) == 2


def test_remove_existing_task_returns_true():
    tasks = ["Read", "Practice"]

    result = remove_task(tasks, "Read")

    assert result is True
    assert tasks == ["Practice"]


def test_add_task_rejects_empty_title():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "")


def test_add_task_rejects_spaces_only():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "   ")


def test_add_task_trims_spaces():
    tasks = []

    add_task(tasks, "  Read  ")

    assert tasks == ["Read"]


def test_remove_missing_task():
    tasks = ["Read"]

    result = remove_task(tasks, "Practice")

    assert result is False