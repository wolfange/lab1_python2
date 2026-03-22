"""Задачи из JSON-файла."""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from lab1.task import Task


class FileTaskSource:
    """Читает массив объектов вида {\"id\": ..., \"payload\": ...}."""

    def __init__(self, path: str | Path) -> None:
        self._path = Path(path)

    def get_tasks(self) -> Iterator[Task]:
        raw = json.loads(self._path.read_text(encoding="utf-8"))
        if not isinstance(raw, list):
            msg = "Ожидался JSON-массив задач"
            raise ValueError(msg)
        for item in raw:
            yield _item_to_task(item)


def _item_to_task(item: Any) -> Task:
    if not isinstance(item, dict):
        msg = "Каждая задача должна быть объектом JSON"
        raise TypeError(msg)
    if "id" not in item:
        msg = "У задачи должен быть ключ id"
        raise ValueError(msg)
    return Task(id=str(item["id"]), payload=item.get("payload"))
