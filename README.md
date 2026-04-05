# QA trainee assignment — Задание 2.1 (API)

Автоматизированные API-тесты для сервиса объявлений `https://qa-internship.avito.com`.

## Стек

- Python 3.11+
- `pytest`
- `requests`
- `allure-pytest`
- `ruff` (линтер и форматтер)

## Структура

- `tests/api_client.py` — клиент для API
- `tests/conftest.py` — фикстуры и генерация тестовых данных
- `tests/test_items_api.py` — автотесты
- `TESTCASES.md` — ручные тест-кейсы
- `BUGS.md` — баг-репорты

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest
```

## Allure отчёт (опционально)

1. Запустить тесты с сохранением результатов:

```bash
pytest --alluredir=allure-results
```

2. Сгенерировать HTML-отчёт:

```bash
allure generate allure-results -o allure-report --clean
```

3. Открыть отчёт локально:

```bash
allure open allure-report
```

> Требуется установленный Allure CLI.

## Линтер и форматтер

Проверка:

```bash
ruff check .
```

Автоисправления линтера:

```bash
ruff check . --fix
```

Форматирование:

```bash
ruff format .
```

## Примечания по стабильности

- Стенд общий для всех кандидатов, поэтому тесты используют уникальные данные.
- Тесты не зависят от фиксированного количества элементов и конкретных чужих записей.
