"""Контракт источника задач через typing.Protocol и runtime-проверки."""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol, runtime_checkable

from lab1.task import Task


@runtime_checkable
class TaskSource(Protocol):
    """Поведенческий контракт: источник отдаёт последовательность задач."""

    def get_tasks(self) -> Iterable[Task]:
        """Вернуть задачи из источника (лениво или списком — на усмотрение реализации)."""
        ...


def validate_task_source(obj: object) -> TaskSource:
    """Runtime-проверка: объект реализует TaskSource (duck typing + Protocol)."""
    if not isinstance(obj, TaskSource):
        msg = f"{type(obj).__name__!r} не соответствует контракту TaskSource"
        raise TypeError(msg)
    return obj


def is_task_source_type(cls: type) -> bool:
    """Проверка класса на структурную совместимость с TaskSource (issubclass)."""
    return issubclass(cls, TaskSource)
