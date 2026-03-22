"""Упрощённый компонент, имитирующий внешний API как источник задач."""

from __future__ import annotations

from collections.abc import Iterator

from lab1.task import Task


class ApiStubTaskSource:
    """Заглушка: заранее заданный набор задач (как ответ «сервиса»)."""

    def __init__(self, tasks: list[Task]) -> None:
        self._tasks = list(tasks)

    def get_tasks(self) -> Iterator[Task]:
        return iter(self._tasks)
