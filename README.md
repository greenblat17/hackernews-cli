# HackerNews CLI

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
![Coverage](https://img.shields.io/badge/coverage-89%25%20%2F%2090.12%25-brightgreen)
![Style](https://img.shields.io/badge/code%20style-ruff-black)
![License](https://img.shields.io/badge/license-MIT-green)

CLI-утилита для просмотра новостей, комментариев и профилей пользователей Hacker News через публичный REST API.

Проект содержит две независимые реализации:

- `codex/` — версия, реализованная с помощью Codex;
- `cursor/` — версия, реализованная с помощью Cursor.

## API

Используется публичный Hacker News Firebase API.

Базовый URL:

```text
https://hacker-news.firebaseio.com/v0
```

Основные endpoints:

| Команда CLI | REST API |
| --- | --- |
| `top` | `GET /topstories.json`, затем `GET /item/{id}.json` |
| `new` | `GET /newstories.json`, затем `GET /item/{id}.json` |
| `best` | `GET /beststories.json`, затем `GET /item/{id}.json` |
| `ask` | `GET /askstories.json`, затем `GET /item/{id}.json` |
| `show` | `GET /showstories.json`, затем `GET /item/{id}.json` |
| `comments <id>` | `GET /item/{id}.json`, затем `GET /item/{comment_id}.json` |
| `user <username>` | `GET /user/{username}.json` |

## Установка

Установка версии `codex`:

```bash
cd codex
pip install -e ".[dev]"
```

Установка версии `cursor`:

```bash
cd cursor
pip install -e ".[dev]"
```

Обе версии устанавливают CLI-команду `hn`. Если нужно переключаться между версиями, устанавливайте нужную версию последней или запускайте ее напрямую:

```bash
python3 -m hn_cli.cli --help
```

## Использование

Примеры команд:

```bash
hn top --limit 5
hn new --limit 10
hn best --limit 5
hn ask --limit 5
hn show --limit 5
hn comments 123456 --limit 5 --depth 2
hn user pg
```

JSON-вывод:

```bash
hn top --limit 3 --json
hn user pg --json
```

Запуск без установки из конкретной папки версии:

```bash
cd codex
python3 -m hn_cli.cli top --limit 5
```

```bash
cd cursor
python3 -m hn_cli.cli top --limit 5
```

## Конфигурация

Настройки задаются через `.env` или переменные окружения.

Пример:

```text
HN_API_BASE_URL=https://hacker-news.firebaseio.com/v0
HN_DEFAULT_LIMIT=10
HN_REQUEST_TIMEOUT=10
HN_LOG_LEVEL=INFO
```

Логи пишутся в файл:

```text
logs/hn_cli.log
```

В консоль выводятся предупреждения и ошибки.

## Сравнение подходов

Подробное сравнение двух реализаций находится в файле:

```text
comparison.md
```

Краткий итог:

| Критерий | Codex | Cursor |
| --- | --- | --- |
| Unit-тесты | `18 passed` | `22 passed` |
| Покрытие | `89%` | `90.12%` |
| Стиль кода | `ruff check` проходит | `ruff check` проходит |
| REST API smoke-test | проходит | проходит |
| Особенности | Хорошо задокументированный план и процесс | Больше тестов, есть `models.py` |

Обе версии реализуют все команды из ТЗ и успешно работают с Hacker News API.

## Скриншоты работы

Пример вывода команды `top`:

```text
                            Top Hacker News stories
┏━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
┃ # ┃       ID ┃ Title       ┃ By        ┃ Score ┃ Comments ┃ URL              ┃
┡━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━┩
│ 1 │ 48247325 │ On The <dl> │ ravenical │   187 │       59 │ https://benmyer… │
└───┴──────────┴─────────────┴───────────┴───────┴──────────┴──────────────────┘
```

Пример JSON-вывода:

```json
[
  {
    "id": 48247325,
    "title": "On The <dl>",
    "by": "ravenical",
    "score": 187,
    "descendants": 59
  }
]
```

## Тестирование

Проверка версии `codex`:

```bash
cd codex
python3 -m pytest --cov=hn_cli --cov-report=term
python3 -m ruff check .
python3 -m hn_cli.cli top --limit 1
```

Проверка версии `cursor`:

```bash
cd cursor
python3 -m pytest --cov=hn_cli --cov-report=term
python3 -m ruff check .
python3 -m hn_cli.cli top --limit 1
```

Последние результаты проверки:

```text
codex: 18 passed, coverage 89%, ruff passed
cursor: 22 passed, coverage 90.12%, ruff passed
```

## Структура проекта

```text
.
├── codex/
│   ├── hn_cli/
│   ├── tests/
│   ├── docs/
│   ├── README.md
│   └── pyproject.toml
├── cursor/
│   ├── hn_cli/
│   ├── tests/
│   ├── docs/
│   ├── README.md
│   └── pyproject.toml
├── docs/
│   ├── FUNCTIONAL_REQUIREMENTS.md
│   ├── TECHNICAL_REQUIREMENTS.md
│   ├── TECHNICAL_SPEC.md
│   └── SESSION_LOG_2026-05-23_19-39-26_MSK.md
├── comparison.md
├── README.md
└── LICENSE
```

## Лицензия

Проект распространяется под лицензией MIT.
