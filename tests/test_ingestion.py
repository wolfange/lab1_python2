"""Тесты модуля приёма задач."""

import pytest

from lab1.ingestion import TaskIngestion
from lab1.sources import ApiStubTaskSource, GeneratorTaskSource
from lab1.task import Task


class TestTaskIngestion:
    def test_register_and_collect_all_order(self) -> None:
        ing = TaskIngestion()
        ing.register("a", ApiStubTaskSource([Task(id="1", payload="a")]))
        ing.register("b", GeneratorTaskSource(lambda: [Task(id="2", payload="b")]))
        assert ing.collect_all() == [
            Task(id="1", payload="a"),
            Task(id="2", payload="b"),
        ]

    def test_collect_from(self) -> None:
        ing = TaskIngestion()
        ing.register("only", ApiStubTaskSource([Task(id="z", payload={})]))
        assert ing.collect_from("only") == [Task(id="z", payload={})]

    def test_unknown_source(self) -> None:
        ing = TaskIngestion()
        with pytest.raises(KeyError):
            ing.collect_from("missing")

    def test_source_names(self) -> None:
        ing = TaskIngestion()
        ing.register("x", ApiStubTaskSource([]))
        assert ing.source_names() == ("x",)

    def test_iter_sources(self) -> None:
        ing = TaskIngestion()
        ing.register("x", ApiStubTaskSource([Task(id="1", payload=0)]))
        pairs = list(ing.iter_sources())
        assert len(pairs) == 1
        assert pairs[0][0] == "x"
        assert list(pairs[0][1].get_tasks()) == [Task(id="1", payload=0)]

    def test_register_validates_protocol(self) -> None:
        ing = TaskIngestion()

        class Nope:
            pass

        with pytest.raises(TypeError):
            ing.register("bad", Nope())
