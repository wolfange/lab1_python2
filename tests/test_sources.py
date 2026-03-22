"""Тесты источников задач."""

import json
from pathlib import Path

import pytest

from lab1.sources import ApiStubTaskSource, FileTaskSource, GeneratorTaskSource
from lab1.task import Task


class TestFileTaskSource:
    def test_reads_json_array(self, tmp_path: Path) -> None:
        p = tmp_path / "t.json"
        p.write_text(
            json.dumps(
                [
                    {"id": "a", "payload": {"x": 1}},
                    {"id": "b", "payload": None},
                ],
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        src = FileTaskSource(p)
        tasks = list(src.get_tasks())
        assert len(tasks) == 2
        assert tasks[0] == Task(id="a", payload={"x": 1})
        assert tasks[1] == Task(id="b", payload=None)

    def test_rejects_non_array(self, tmp_path: Path) -> None:
        p = tmp_path / "bad.json"
        p.write_text(json.dumps({"id": "1"}), encoding="utf-8")
        with pytest.raises(ValueError, match="массив"):
            list(FileTaskSource(p).get_tasks())

    def test_rejects_item_without_id(self, tmp_path: Path) -> None:
        p = tmp_path / "bad2.json"
        p.write_text(json.dumps([{"payload": 1}]), encoding="utf-8")
        with pytest.raises(ValueError, match="id"):
            list(FileTaskSource(p).get_tasks())

    def test_rejects_non_object_item(self, tmp_path: Path) -> None:
        p = tmp_path / "bad3.json"
        p.write_text(json.dumps([1, 2]), encoding="utf-8")
        with pytest.raises(TypeError, match="объектом"):
            list(FileTaskSource(p).get_tasks())


class TestGeneratorTaskSource:
    def test_factory(self) -> None:
        def factory() -> list[Task]:
            return [Task(id="g1", payload="x")]

        src = GeneratorTaskSource(factory)
        assert list(src.get_tasks()) == [Task(id="g1", payload="x")]


class TestApiStubTaskSource:
    def test_iterates_preset(self) -> None:
        ts = [Task(id="1", payload=1), Task(id="2", payload=2)]
        src = ApiStubTaskSource(ts)
        assert list(src.get_tasks()) == ts
