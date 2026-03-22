"""Тесты модели Task."""

from dataclasses import FrozenInstanceError

import pytest

from lab1.task import Task


class TestTask:
    def test_task_fields(self) -> None:
        t = Task(id="x-1", payload={"a": 1})
        assert t.id == "x-1"
        assert t.payload == {"a": 1}

    def test_task_frozen(self) -> None:
        t = Task(id="a", payload=None)
        with pytest.raises(FrozenInstanceError):
            t.id = "b"  # type: ignore[misc]
