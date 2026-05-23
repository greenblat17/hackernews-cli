# Сравнительный отчёт: Codex vs Cursor

Дата отчёта: `2026-05-23`  
Проект: **HackerNews CLI**  
Среда проверки: Python 3.9+, macOS

## 1. Описание проекта

Цель — CLI-утилита `hn` для просмотра новостей, комментариев и профилей пользователей Hacker News через публичный REST API (`https://hacker-news.firebaseio.com/v0`).

Две независимые реализации:

| Папка | Инструмент | Назначение |
| --- | --- | --- |
| `codex/` | Codex | Первая версия |
| `cursor/` | Cursor | Вторая версия (реализована с нуля, без копирования `codex/`) |

Общий набор команд (7):

- `top`, `new`, `best`, `ask`, `show` — списки историй (`--limit`, `--json`);
- `comments <id>` — комментарии (`--limit`, `--depth`, `--json`);
- `user <username>` — профиль пользователя (`--json`).

Требования: [docs/FUNCTIONAL_REQUIREMENTS.md](docs/FUNCTIONAL_REQUIREMENTS.md), [docs/TECHNICAL_REQUIREMENTS.md](docs/TECHNICAL_REQUIREMENTS.md).

---

## 2. Структура проектов

```text
codex/                          cursor/
├── hn_cli/                     ├── hn_cli/
│   ├── __init__.py             │   ├── __init__.py
│   ├── api.py                  │   ├── api.py
│   ├── cli.py                  │   ├── cli.py
│   ├── config.py               │   ├── config.py
│   ├── errors.py               │   ├── errors.py
│   ├── formatters.py           │   ├── formatters.py
│   └── logging_config.py       │   ├── logging_config.py
│                               │   └── models.py          ← только в Cursor
├── tests/                      ├── tests/
│   ├── test_api.py             │   ├── test_api.py
│   ├── test_cli.py             │   ├── test_cli.py
│   └── test_formatters.py      │   ├── test_formatters.py
│                               │   └── test_errors.py     ← только в Cursor
├── docs/api.md                 ├── docs/api.md
├── README.md                   ├── README.md
├── pyproject.toml              ├── pyproject.toml
├── .env.example                ├── .env.example
└── .gitignore                  └── .gitignore
```

Оба пакета публикуются как `hackernews-cli` с entry point `hn`. **Одновременно в PATH активна только последняя установленная версия:**

```bash
pip install -e ./codex    # команда hn → codex
pip install -e ./cursor   # команда hn → cursor
```

---

## 3. Технические отличия

| Аспект | Codex | Cursor |
| --- | --- | --- |
| Модели данных | Работа с `dict` из API | Dataclasses: `Story`, `UserProfile`, `Comment` + `to_dict()` |
| Модуль `models.py` | Нет | Есть |
| Получение item | `get_item()` → `dict` | `get_item_raw()` → `dict`, парсинг в модели в `get_stories()` / `get_user()` |
| Логи в файл | `logs/hn_cli.log`, уровень из `HN_LOG_LEVEL` | То же |
| Логи в консоль | Только `WARNING+`, короткий формат | Тот же уровень, что `HN_LOG_LEVEL`, полный формат, `stderr` |
| `pytest-cov` `fail_under=60` | Нет в `pyproject.toml` | Есть |
| Файлов тестов | 3 | 4 (`+ test_errors.py`) |
| Тест `clean_html` | Нет | Есть в `test_formatters.py` |

Общее: `click`, `requests`, `rich`, `python-dotenv`, `responses`, `ruff`; конфиг через `.env`; обработка `APIError`, `NotFoundError`, `ValidationError`.

---

## 4. Процесс разработки и промпты

Журналы сессий:

- Codex и ранняя документация: [docs/SESSION_LOG_2026-05-23_19-39-26_MSK.md](docs/SESSION_LOG_2026-05-23_19-39-26_MSK.md)
- Cursor: [docs/SESSION_LOG_2026-05-23_19-46-25_MSK.md](docs/SESSION_LOG_2026-05-23_19-46-25_MSK.md)

### Codex — ключевые промпты

1. Создание ТЗ и файлов требований в `docs/`.
2. *«реализуем CLI в codex на основе FUNCTIONAL/TECHNICAL_REQUIREMENTS, unit-тесты, конфиг, логирование; план через AskQuestion»*.
3. *«Implement the plan»* — поэтапная реализация и прогон тестов.

**Уточнения через AskQuestion (Codex):**

- формат: `pyproject` пакет;
- моки: `responses`;
- консоль: только ошибки (`WARNING+`).

### Cursor — ключевые промпты

1. *«прочитай файлы в docs»* — анализ требований.
2. *«реализуем CLI в cursor/, план через AskQuestion, не копировать codex»*.
3. *«Implement the plan»* — реализация по плану.
4. *«запусти CLI и проверь»* — smoke-тесты на живом API.

**Уточнения через AskQuestion (Cursor):**

- реализация с нуля, без копирования `codex/`;
- консоль: тот же уровень, что `HN_LOG_LEVEL`;
- полный пакет: README, `docs/api.md`, `.env.example`, `.gitignore`.

**Вывод:** оба инструмента использовали планирование до кода; различия — в выбранной политике логов и в том, что Cursor явно отделил модели данных.

---

## 5. Сравнение по критериям (ИИ и код)

| Критерий | Codex | Cursor |
| --- | --- | --- |
| Понимание контекста | Следование ТЗ, план до реализации | Следование ТЗ, план + явный отказ от копирования `codex/` |
| Качество кода | 7 модулей, модульная структура | 8 модулей, типизированные модели |
| Поддержка диалога | Уточнения через AskQuestion, журнал сессии | То же + отдельный SESSION_LOG |
| Скорость / итерации | План → код → правки по тестам (в т.ч. Python 3.9) | План → полная реализация → проверка CLI |
| Обработка ошибок | Исключения, валидация `--limit`/`--depth`, понятные сообщения | То же + `test_errors.py` |
| Креативность | Rich-таблицы, JSON, `.env`, двухуровневые логи | + dataclasses, единый уровень логов в консоли |
| Документирование | README, `docs/api.md`, SESSION_LOG | README, `docs/api.md`, SESSION_LOG |
| Производительность | Загрузка первых `limit` ID | Аналогично |
| REST API | Firebase API, smoke-test OK | Firebase API, smoke-test OK |
| Тестирование | 18 тестов, ~89% | 22 теста, ~90% |
| PEP 8 / стиль | `ruff` без замечаний | `ruff` без замечаний |

---

## 6. Проверка работоспособности

### Codex

```bash
cd codex
pip install -e ".[dev]"
pytest --cov=hn_cli --cov-report=term-missing
ruff check .
hn --help
hn top --limit 1
```

Результат (2026-05-23):

```text
18 passed
coverage: ~89%
ruff: All checks passed
hn top --limit 1: OK (live API)
```

### Cursor

```bash
cd cursor
pip install -e ".[dev]"
pytest --cov=hn_cli --cov-fail-under=60
ruff check .
hn --help
hn top --limit 1
```

Результат (2026-05-23):

```text
22 passed
coverage: 90.12%
ruff: All checks passed
hn top --limit 1: OK (live API)
```

Проверенные команды Cursor на живом API: `top`, `new`, `best`, `ask`, `show`, `user`, `comments`, `--json`, обработка невалидного `--limit` и несуществующего пользователя.

---

## 7. Чеклист требований задания

| № | Критерий | Codex | Cursor | Примечание |
| --- | --- | --- | --- | --- |
| 1 | CLI использует REST API | ✅ | ✅ | Hacker News Firebase API |
| 2 | Обе версии работают без ошибок | ✅ | ✅ | Тесты и smoke-test пройдены |
| 3 | Все команды по ТЗ | ✅ | ✅ | 7 команд |
| 4 | PEP 8 | ✅ | ✅ | `ruff check .` |
| 5 | Unit-тесты (>60%) | ✅ (~89%) | ✅ (~90%) | |
| 6 | README: API, установка, примеры | ✅ | ✅ | + `docs/api.md` |
| 7 | Сохранены промпты и диалоги | ✅ | ✅ | `docs/SESSION_LOG_*.md` |
| 8 | Отчёт с детальным сравнением | ✅ | ✅ | Этот файл |
| 9 | Структура репозитория | ⚠️ | ⚠️ | Папки по ТЗ; git/корневой README — на уровне `prompt/` |
| 10 | Badges, лицензия, `.gitignore` | ⚠️ | ⚠️ | `.gitignore` в подпроектах; LICENSE/badges — при публикации на GitHub |

---

## 8. Выводы

Обе версии соответствуют основным требованиям:

- REST API Hacker News;
- 7 команд с опциями `--limit`, `--json`, `--depth`;
- конфигурация через `.env`;
- логирование в `logs/hn_cli.log`;
- unit-тесты с покрытием >60%;
- документация и журналы промптов.

**Codex** сильнее в пошаговом согласовании решений до кода и в раздельной политике логов (файл — подробно, консоль — только предупреждения и ошибки).

**Cursor** сильнее в явных моделях данных (`models.py`), расширенном наборе тестов и жёсткой проверке покрытия в `pyproject.toml`.

---

## 9. Рекомендации

### Для будущих CLI-проектов

1. Сначала ТЗ и отдельный план (с уточняющими вопросами).
2. Реализация небольшими частями с тестами и линтером после каждого шага.
3. Smoke-test на реальном API, не только моки.
4. Явные модели данных (подход Cursor).
5. Единая политика логирования, согласованная с ТЗ.

### Объединение сильных сторон обеих версий

- модульная структура и процесс планирования из **Codex**;
- `models.py` и `test_errors.py` из **Cursor**;
- `pytest-cov` с `fail_under=60` в `pyproject.toml`;
- корневой README с описанием двух версий;
- GitHub: LICENSE, badges, Actions для `pytest` + `ruff`.

---

## 10. Итоговое сравнение эффективности

| Инструмент | Сильные стороны | Ограничения | Итог |
| --- | --- | --- | --- |
| **Codex** | Планирование, стабильная структура, понятные ошибки, 18 тестов | Нет `models.py`, меньше тестов, консольные логи только WARNING+ | Удобен для пошаговой разработки с контролем требований |
| **Cursor** | Модели данных, 22 теста, покрытие 90%, единые уровни логов | Две версии `hn` конфликтуют при одновременной установке | Удобен для быстрой полной реализации в IDE |

**Общий вывод:** обе версии успешно решают задачу. Для защиты: `codex/` — как версия с подробно задокументированным процессом; `cursor/` — как вторая реализация с акцентом на модели и тесты. Оптимальный продакшен-вариант — гибрид обоих подходов (см. раздел 9).
