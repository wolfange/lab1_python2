# Лабораторная работа №1. Источники задач и контракты

## Описание

Реализация подсистемы приёма задач для абстрактной платформы обработки задач. Задачи поступают из разных источников, не связанных общим базовым классом, но соблюдающих единый поведенческий контракт на основе `typing.Protocol` и duck typing. Агрегатор `TaskIngestion` собирает задачи из зарегистрированных источников без изменения существующего кода при добавлении новых типов источников.

## Требования

- Python >= 3.10

## Установка

```bash
git clone https://github.com/wolfange/lab1_python2.git
cd lab1_python2

# Установка в режиме разработки
pip install -e .

# Зависимости для тестов и покрытия
pip install -e ".[dev]"
```

## Структура проекта

```
lab1_python2/
├── src/lab1/
│   ├── __init__.py          # Экспорт публичного API
│   ├── task.py              # Модель задачи Task (id, payload)
│   ├── contracts.py         # TaskSource (Protocol), validate_task_source, is_task_source_type
│   ├── ingestion.py         # TaskIngestion — регистрация и сбор задач
│   ├── sources/
│   │   ├── file_source.py   # FileTaskSource — задачи из JSON-файла
│   │   ├── generator_source.py  # GeneratorTaskSource — программная генерация
│   │   └── api_stub.py      # ApiStubTaskSource — API-заглушка
│   └── main.py              # Точка входа, демонстрация
├── tests/                   # Модульные тесты
├── pyproject.toml           # Конфигурация проекта и pytest/coverage
├── Dockerfile               # Сборка образа и прогон тестов в контейнере
├── .dockerignore
└── README.md                # Этот файл
```

## Основные компоненты

### 1. Модель задачи `Task`

Небольшая структура данных (dataclass):

- `id` — уникальный идентификатор задачи (строка);
- `payload` — произвольные данные задачи (любой тип).

### 2. Контракт `TaskSource`

- Описан через `typing.Protocol` и `@runtime_checkable`.
- Единственное обязательное поведение: метод `get_tasks()`, возвращающий `Iterable[Task]`.
- Общий базовый класс для источников **не** используется (соблюдение задания).
- Runtime-проверка: `validate_task_source(obj)` — `isinstance(obj, TaskSource)`.
- Проверка класса: `is_task_source_type(cls)` — `issubclass(cls, TaskSource)`.

### 3. `TaskIngestion`

Центральный модуль приёма задач:

- `register(name, source)` — регистрирует источник после проверки контракта;
- `collect_all()` — собирает задачи из всех источников в порядке регистрации;
- `collect_from(name)` — задачи только из указанного источника;
- `source_names()`, `iter_sources()` — обход зарегистрированных источников.

Новый тип источника добавляется отдельным классом с методом `get_tasks()` и регистрацией в `TaskIngestion` без правок существующих модулей (кроме точки сборки/конфигурации при необходимости).

### 4. Реализации источников

- **FileTaskSource** — читает JSON-массив объектов вида `{"id": ..., "payload": ...}`.
- **GeneratorTaskSource** — оборачивает фабрику `Callable[[], Iterable[Task]]`.
- **ApiStubTaskSource** — заранее заданный список задач (имитация ответа внешнего API).

### 5. Демонстрация (`main`)

В `main` создаются три источника (заглушка, генератор, файл во временном каталоге), регистрируются в `TaskIngestion` и выводятся собранные задачи.

## Использование

### Базовый запуск демо

```bash
python -m lab1.main
```

или

```bash
python3 -m lab1.main
```

(после `pip install -e .`.)

### Программное использование

```python
from lab1 import Task, TaskIngestion
from lab1.sources import ApiStubTaskSource

ingestion = TaskIngestion()
ingestion.register("jobs", ApiStubTaskSource([Task(id="1", payload={"action": "notify"})]))
tasks = ingestion.collect_all()
```

### Тестирование

```bash
pytest
```

С покрытием (в задании не менее 80%):

```bash
pytest --cov=lab1 --cov-report=term-missing
```

## Особенности реализации

1. **Контрактное программирование**: `Protocol` + `@runtime_checkable`, явные проверки `isinstance` / `issubclass`, аннотации типов у публичных функций и методов.
2. **Расширяемость**: новые источники подключаются через `register`, без изменения кода `TaskIngestion` и существующих реализаций.
3. **Структура пакета**: код в `src/lab1/`, импорт `lab1.*` после установки в editable-режиме.

## Docker

Сборка образа и прогон тестов внутри контейнера:

```bash
docker build -t lab1-python2 .
docker run --rm lab1-python2
```

## Чему я научился

В ходе выполнения лабораторной работы я закрепил следующие темы:

1. **Duck typing и протоколы**: описание поведения источников через `typing.Protocol` без общего базового класса.
2. **Runtime-проверки**: `@runtime_checkable`, осмысленное использование `isinstance` и `issubclass` относительно контракта.
3. **Архитектура под расширение**: регистрация новых источников без правок ядра приёма задач.
4. **Типизация**: аннотации типов для публичных API и согласованность с контрактом.
5. **Тестирование**: модульные тесты в `pytest`, контроль покрытия кода (`pytest-cov`).
6. **Структура пакета**: оформление проекта через `pyproject.toml`, разделение `src/lab1` и `tests`, по аналогии с другими лабораторными работами (например, [lab4](https://github.com/wolfange/lab4)).
