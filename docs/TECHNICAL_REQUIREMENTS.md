# Технические требования: HackerNews CLI

## 1. Используемый REST API

Проект использует публичный REST API Hacker News Firebase API.

Базовый URL:

```text
https://hacker-news.firebaseio.com/v0
```

## 2. Соответствие команд REST API endpoints

| Команда | REST API |
| --- | --- |
| `hn top --limit 5` | `GET https://hacker-news.firebaseio.com/v0/topstories.json`, затем `GET https://hacker-news.firebaseio.com/v0/item/{id}.json` для каждой новости |
| `hn new --limit 10` | `GET https://hacker-news.firebaseio.com/v0/newstories.json`, затем `GET https://hacker-news.firebaseio.com/v0/item/{id}.json` для каждой новости |
| `hn best --limit 5` | `GET https://hacker-news.firebaseio.com/v0/beststories.json`, затем `GET https://hacker-news.firebaseio.com/v0/item/{id}.json` для каждой новости |
| `hn ask --limit 5` | `GET https://hacker-news.firebaseio.com/v0/askstories.json`, затем `GET https://hacker-news.firebaseio.com/v0/item/{id}.json` для каждого поста |
| `hn show --limit 5` | `GET https://hacker-news.firebaseio.com/v0/showstories.json`, затем `GET https://hacker-news.firebaseio.com/v0/item/{id}.json` для каждого поста |
| `hn comments 123456` | `GET https://hacker-news.firebaseio.com/v0/item/123456.json`, затем `GET https://hacker-news.firebaseio.com/v0/item/{comment_id}.json` для комментариев |
| `hn user pg` | `GET https://hacker-news.firebaseio.com/v0/user/pg.json` |

## 3. Основные библиотеки

Планируемые библиотеки:

- `requests` — выполнение HTTP-запросов к Hacker News API.
- `click` — создание CLI-команд, аргументов и опций.
- `rich` — форматированный вывод таблиц, панелей и сообщений об ошибках в терминале.
- `python-dotenv` — загрузка переменных окружения из `.env`, если понадобится настройка окружения.
- `pytest` — unit-тестирование.
- `responses` или `requests-mock` — мокирование HTTP-запросов в тестах.
- `ruff` или `flake8` — проверка стиля кода.

## 4. Предполагаемая структура проекта

```text
hackernews-cli/
├── hn_cli/
│   ├── __init__.py
│   ├── cli.py
│   ├── api.py
│   ├── models.py
│   ├── formatters.py
│   ├── config.py
│   ├── errors.py
│   └── logging_config.py
├── tests/
│   ├── test_api.py
│   ├── test_cli.py
│   ├── test_formatters.py
│   └── test_errors.py
├── docs/
│   └── api.md
├── logs/
├── .env.example
├── .gitignore
├── README.md
├── comparison.md
├── pyproject.toml
└── TECHNICAL_SPEC.md
```

Назначение основных модулей:

- `cli.py` — регистрация команд `top`, `new`, `best`, `ask`, `show`, `comments`, `user`.
- `api.py` — клиент для Hacker News REST API.
- `models.py` — структуры данных для историй, комментариев и пользователей.
- `formatters.py` — форматирование вывода для консоли и JSON.
- `config.py` — настройки приложения.
- `errors.py` — пользовательские исключения.
- `logging_config.py` — настройка логирования.

## 5. Обработка ошибок

Утилита должна обрабатывать следующие ситуации:

- Нет подключения к интернету.
- API Hacker News недоступен или возвращает ошибку.
- Запрошенный item ID не существует.
- Пользователь с указанным username не найден.
- У item отсутствуют комментарии.
- Пользователь передал некорректный `--limit`, например отрицательное число.
- Пользователь передал некорректный `--depth`, например `0` или отрицательное число.
- Ответ API имеет неожиданный формат.

При ошибках программа должна:

- выводить понятное сообщение в консоль;
- завершаться с ненулевым кодом выхода для критических ошибок;
- записывать технические детали в лог;
- не показывать пользователю необработанный traceback в обычном режиме.

Пример сообщения:

```text
Error: Hacker News item with ID 123456 was not found.
```

## 6. Конфигурация

Так как Hacker News API не требует API-ключа, обязательная конфигурация минимальна.

Планируемые настройки:

| Параметр | Источник | Значение по умолчанию | Описание |
| --- | --- | --- | --- |
| `HN_API_BASE_URL` | `.env` или переменная окружения | `https://hacker-news.firebaseio.com/v0` | Базовый URL API |
| `HN_DEFAULT_LIMIT` | `.env` или переменная окружения | `10` | Количество элементов по умолчанию |
| `HN_REQUEST_TIMEOUT` | `.env` или переменная окружения | `10` | Таймаут HTTP-запроса в секундах |
| `HN_LOG_LEVEL` | `.env` или переменная окружения | `INFO` | Уровень логирования |

Пример `.env.example`:

```text
HN_API_BASE_URL=https://hacker-news.firebaseio.com/v0
HN_DEFAULT_LIMIT=10
HN_REQUEST_TIMEOUT=10
HN_LOG_LEVEL=INFO
```

## 7. Логирование

Логирование должно использовать стандартный модуль `logging`.

Требования:

- уровень логирования берется из `HN_LOG_LEVEL`;
- по умолчанию используется уровень `INFO`;
- ошибки сетевых запросов и неожиданные ответы API логируются на уровне `ERROR`;
- отладочная информация о URL запросов может логироваться на уровне `DEBUG`;
- лог-файл создается по пути `logs/hn_cli.log`;
- директория `logs/` должна создаваться автоматически при первом запуске.

Пример лог-сообщения:

```text
2026-05-23 12:00:00 ERROR Failed to fetch item 123456: timeout
```

## 8. Тестирование

Минимальный набор unit-тестов:

1. Проверка получения списка ID популярных историй через `topstories.json`.
2. Проверка получения списка ID новых историй через `newstories.json`.
3. Проверка получения данных item по ID.
4. Проверка обработки несуществующего item ID.
5. Проверка получения профиля пользователя.
6. Проверка обработки несуществующего пользователя.
7. Проверка ограничения количества историй через `--limit`.
8. Проверка ошибки при отрицательном `--limit`.
9. Проверка форматирования обычного консольного вывода.
10. Проверка JSON-вывода через опцию `--json`.

Тесты должны запускаться командой:

```bash
$ pytest
```

Ожидаемое покрытие тестами: не менее `60%`.
