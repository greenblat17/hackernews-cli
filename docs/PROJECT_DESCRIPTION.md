# HackerNews CLI

CLI-утилита для просмотра новостей, комментариев и профилей пользователей Hacker News с использованием публичного REST API.

## Команды

| Команда | Описание | API |
| --- | --- | --- |
| `top` | Выводит список самых популярных новостей | `GET https://hacker-news.firebaseio.com/v0/topstories.json` |
| `new` | Выводит список новых новостей | `GET https://hacker-news.firebaseio.com/v0/newstories.json` |
| `best` | Выводит список лучших новостей | `GET https://hacker-news.firebaseio.com/v0/beststories.json` |
| `ask` | Выводит посты из раздела Ask HN | `GET https://hacker-news.firebaseio.com/v0/askstories.json` |
| `show` | Выводит посты из раздела Show HN | `GET https://hacker-news.firebaseio.com/v0/showstories.json` |
| `comments <id>` | Показывает комментарии к новости | `GET https://hacker-news.firebaseio.com/v0/item/{id}.json` |
| `user <username>` | Показывает информацию о пользователе | `GET https://hacker-news.firebaseio.com/v0/user/{username}.json` |
