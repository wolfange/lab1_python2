"""Модель задачи: идентификатор и полезная нагрузка."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class Task:
    """Единица работы: что сделать (payload) и уникальный id."""

    id: str
    payload: Any
