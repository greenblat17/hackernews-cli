# HackerNews CLI

CLI-утилита для просмотра новостей, комментариев и профилей пользователей Hacker News через публичный REST API.

## Установка

```bash
pip install -e ".[dev]"
```

## Использование

```bash
hn top --limit 5
hn new --limit 10
hn best --limit 5
hn ask --limit 5
hn show --limit 5
hn comments 123456 --limit 5 --depth 2
hn user pg
```

Для JSON-вывода добавьте `--json`:

```bash
hn top --limit 3 --json
```

## Конфигурация

Настройки можно задать через `.env` или переменные окружения:

```text
HN_API_BASE_URL=https://hacker-news.firebaseio.com/v0
HN_DEFAULT_LIMIT=10
HN_REQUEST_TIMEOUT=10
HN_LOG_LEVEL=INFO
```

## Логирование

Логи пишутся в файл `logs/hn_cli.log`. В консоль выводятся предупреждения и ошибки.

## Тесты

```bash
pytest
```
