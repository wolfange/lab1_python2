"""Задачи, порождаемые программно (фабрика итератора)."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator

from lab1.task import Task


class GeneratorTaskSource:
    """Оборачивает функцию, возвращающую итерируемую последовательность задач."""

    def __init__(self, factory: Callable[[], Iterable[Task]]) -> None:
        self._factory = factory

    def get_tasks(self) -> Iterator[Task]:
        yield from self._factory()
