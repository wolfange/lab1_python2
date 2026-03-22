"""Приём задач: регистрация источников по контракту без знания конкретных классов."""

from __future__ import annotations

from collections.abc import Iterable

from lab1.contracts import TaskSource, validate_task_source
from lab1.task import Task


class TaskIngestion:
    """Агрегирует несколько источников; новые источники подключаются без правок этого класса."""

    def __init__(self) -> None:
        self._sources: dict[str, TaskSource] = {}

    def register(self, name: str, source: object) -> None:
        """Регистрирует источник после проверки контракта TaskSource."""
        validated = validate_task_source(source)
        self._sources[name] = validated

    def collect_all(self) -> list[Task]:
        """Собирает задачи из всех зарегистрированных источников по порядку регистрации."""
        out: list[Task] = []
        for name in self._sources:
            out.extend(self._sources[name].get_tasks())
        return out

    def collect_from(self, name: str) -> list[Task]:
        """Задачи только из указанного источника."""
        if name not in self._sources:
            msg = f"Неизвестный источник: {name!r}"
            raise KeyError(msg)
        return list(self._sources[name].get_tasks())

    def source_names(self) -> tuple[str, ...]:
        return tuple(self._sources.keys())

    def iter_sources(self) -> Iterable[tuple[str, TaskSource]]:
        return ((n, self._sources[n]) for n in self._sources)
