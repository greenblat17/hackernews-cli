"""Console and JSON formatters."""

from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from typing import Any

from rich.console import Console
from rich.table import Table


def print_json(data: Any, console: Console) -> None:
    console.print(json.dumps(data, ensure_ascii=False, indent=2), markup=False)


def print_stories(title: str, stories: list[dict[str, Any]], console: Console) -> None:
    table = Table(title=title)
    table.add_column("#", justify="right")
    table.add_column("ID", justify="right")
    table.add_column("Title")
    table.add_column("By")
    table.add_column("Score", justify="right")
    table.add_column("Comments", justify="right")
    table.add_column("URL")

    for index, story in enumerate(stories, start=1):
        table.add_row(
            str(index),
            str(story.get("id", "")),
            str(story.get("title", "")),
            str(story.get("by", "")),
            str(story.get("score", 0)),
            str(story.get("descendants", 0)),
            str(story.get("url") or ""),
        )
    console.print(table)


def print_comments(
    item: dict[str, Any],
    comments: list[dict[str, Any]],
    requested_depth: int,
    console: Console,
) -> None:
    title = item.get("title") or f"Item {item.get('id')}"
    console.print(f"[bold]Comments for:[/bold] {title}")
    if not comments:
        console.print("No comments found.")
        return

    for comment in comments:
        remaining_depth = int(comment.get("_depth", requested_depth))
        indent_level = requested_depth - remaining_depth
        indent = "  " * max(indent_level, 0)
        author = comment.get("by", "unknown")
        text = html.unescape(str(comment.get("text", "")))
        console.print(f"{indent}- [bold]{author}[/bold]: {text}")


def print_user(user: dict[str, Any], console: Console) -> None:
    created = user.get("created")
    created_text = ""
    if isinstance(created, int):
        created_text = datetime.fromtimestamp(created, tz=timezone.utc).date().isoformat()

    console.print(f"[bold]User:[/bold] {user.get('id', '')}")
    console.print(f"[bold]Karma:[/bold] {user.get('karma', 0)}")
    if created_text:
        console.print(f"[bold]Created:[/bold] {created_text}")
    if user.get("about"):
        console.print(f"[bold]About:[/bold] {html.unescape(str(user['about']))}")
    submitted = user.get("submitted") or []
    console.print(f"[bold]Submitted items:[/bold] {len(submitted)}")
