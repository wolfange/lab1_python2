"""Реализации источников задач без общего базового класса."""

from lab1.sources.api_stub import ApiStubTaskSource
from lab1.sources.file_source import FileTaskSource
from lab1.sources.generator_source import GeneratorTaskSource

__all__ = [
    "ApiStubTaskSource",
    "FileTaskSource",
    "GeneratorTaskSource",
]
