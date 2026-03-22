"""
Демонстрация: несколько источников задач через единый контракт TaskSource.
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from lab1.ingestion import TaskIngestion
from lab1.sources import ApiStubTaskSource, FileTaskSource, GeneratorTaskSource
from lab1.task import Task


def _demo() -> None:
    ingestion = TaskIngestion()

    stub = ApiStubTaskSource(
        [
            Task(id="api-1", payload={"action": "notify"}),
            Task(id="api-2", payload={"action": "recalc"}),
        ]
    )
    ingestion.register("stub", stub)

    gen = GeneratorTaskSource(
        lambda: (
            Task(id="gen-a", payload={"n": 1}),
            Task(id="gen-b", payload={"n": 2}),
        )
    )
    ingestion.register("generator", gen)

    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "tasks.json"
        path.write_text(
            json.dumps(
                [
                    {"id": "file-1", "payload": {"src": "disk"}},
                ],
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        ingestion.register("file", FileTaskSource(path))

        tasks = ingestion.collect_all()
        for t in tasks:
            print(f"{t.id}: {t.payload}")


def main() -> None:
    print("Платформа приёма задач (ЛР №1)")
    _demo()


if __name__ == "__main__":
    main()
