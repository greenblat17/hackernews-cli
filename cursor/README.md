# HackerNews CLI

CLI-утилита для просмотра новостей, комментариев и профилей пользователей [Hacker News](https://news.ycombinator.com/) через публичный REST API.

## Установка

```bash
cd cursor
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

После установки доступна команда `hn`.

## Конфигурация

Скопируйте `.env.example` в `.env` и при необходимости измените переменные:

| Переменная | По умолчанию | Описание |
| --- | --- | --- |
| `HN_API_BASE_URL` | `https://hacker-news.firebaseio.com/v0` | Базовый URL API |
| `HN_DEFAULT_LIMIT` | `10` | Количество элементов по умолчанию |
| `HN_REQUEST_TIMEOUT` | `10` | Таймаут HTTP-запроса (сек) |
| `HN_LOG_LEVEL` | `INFO` | Уровень логирования (файл и консоль) |

## Команды

### Списки историй

```bash
hn top --limit 5
hn new --limit 10
hn best --limit 5
hn ask --limit 5
hn show --limit 5
```

Опции: `--limit`, `--json`.

### Комментарии

```bash
hn comments 123456 --limit 10 --depth 2
```

### Профиль пользователя

```bash
hn user pg
```

## Примеры вывода

```bash
$ hn top --limit 2
```

```text
                           Top Hacker News stories
┏━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ # ┃     ID ┃ Title               ┃ By     ┃ Score ┃ Comments ┃ URL                 ┃
...
```

```bash
$ hn top --limit 1 --json
```

```json
[
  {
    "id": 123456,
    "title": "Example story",
    "by": "username",
    "score": 240,
    "descendants": 58,
    "url": "https://example.com"
  }
]
```

## Логирование

При запуске создаётся директория `logs/` и файл `logs/hn_cli.log`. Сообщения с уровнем из `HN_LOG_LEVEL` пишутся и в файл, и в stderr.

## Тесты

```bash
pytest --cov=hn_cli --cov-fail-under=60
ruff check .
```

## Структура проекта

```text
cursor/
├── hn_cli/          # исходный код
├── tests/           # unit-тесты
├── docs/api.md      # соответствие команд и REST API
├── logs/            # логи (создаётся автоматически)
└── pyproject.toml
```

Подробнее об эндпоинтах API: [docs/api.md](docs/api.md).
