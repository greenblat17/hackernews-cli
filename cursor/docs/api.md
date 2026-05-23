# Hacker News API — соответствие команд CLI

Базовый URL: `https://hacker-news.firebaseio.com/v0`

## Команды и эндпоинты

| Команда | REST API |
| --- | --- |
| `hn top --limit 5` | `GET /topstories.json`, затем `GET /item/{id}.json` для каждой новости |
| `hn new --limit 10` | `GET /newstories.json`, затем `GET /item/{id}.json` для каждой новости |
| `hn best --limit 5` | `GET /beststories.json`, затем `GET /item/{id}.json` для каждой новости |
| `hn ask --limit 5` | `GET /askstories.json`, затем `GET /item/{id}.json` для каждого поста |
| `hn show --limit 5` | `GET /showstories.json`, затем `GET /item/{id}.json` для каждого поста |
| `hn comments 123456` | `GET /item/123456.json`, затем `GET /item/{comment_id}.json` для комментариев |
| `hn user pg` | `GET /user/pg.json` |

## Опции CLI

| Опция | Команды | Описание |
| --- | --- | --- |
| `--limit` | top, new, best, ask, show, comments | Максимум элементов (по умолчанию из `HN_DEFAULT_LIMIT`) |
| `--depth` | comments | Глубина вложенности комментариев (по умолчанию `1`) |
| `--json` | все | Вывод в JSON вместо таблицы/текста |

## Коды ошибок

- Сетевые ошибки и таймауты — сообщение в консоль, запись в лог, ненулевой exit code.
- Несуществующий item или user — `NotFoundError` с понятным текстом.
- Некорректный `--limit` или `--depth` — `ValidationError` до обращения к API.
