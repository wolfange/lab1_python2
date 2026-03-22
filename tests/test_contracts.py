"""Тесты контракта TaskSource и runtime-проверок."""

import pytest

from lab1.contracts import TaskSource, is_task_source_type, validate_task_source
from lab1.sources import ApiStubTaskSource, FileTaskSource, GeneratorTaskSource
from lab1.task import Task


class _BadSource:
    """Нет метода get_tasks — не контракт."""

    pass


class TestValidateTaskSource:
    def test_accepts_api_stub(self) -> None:
        src = ApiStubTaskSource([Task(id="1", payload={})])
        out = validate_task_source(src)
        assert out is src

    def test_rejects_bad_object(self) -> None:
        with pytest.raises(TypeError, match="TaskSource"):
            validate_task_source(_BadSource())


class TestIsTaskSourceType:
    def test_issubclass_concrete_sources(self) -> None:
        assert is_task_source_type(ApiStubTaskSource)
        assert is_task_source_type(FileTaskSource)
        assert is_task_source_type(GeneratorTaskSource)

    def test_not_subclass(self) -> None:
        assert not is_task_source_type(_BadSource)


class TestProtocolRuntime:
    def test_isinstance_against_protocol(self) -> None:
        src = GeneratorTaskSource(lambda: iter([Task(id="p", payload=1)]))
        assert isinstance(src, TaskSource)
