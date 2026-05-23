# Hacker News API endpoints

HackerNews CLI uses the public Hacker News Firebase API.

Base URL:

```text
https://hacker-news.firebaseio.com/v0
```

| CLI command | API requests |
| --- | --- |
| `hn top --limit 5` | `GET /topstories.json`, then `GET /item/{id}.json` |
| `hn new --limit 10` | `GET /newstories.json`, then `GET /item/{id}.json` |
| `hn best --limit 5` | `GET /beststories.json`, then `GET /item/{id}.json` |
| `hn ask --limit 5` | `GET /askstories.json`, then `GET /item/{id}.json` |
| `hn show --limit 5` | `GET /showstories.json`, then `GET /item/{id}.json` |
| `hn comments 123456 --limit 5 --depth 2` | `GET /item/123456.json`, then `GET /item/{comment_id}.json` |
| `hn user pg` | `GET /user/pg.json` |
