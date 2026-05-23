"""Console and JSON formatters."""

from __future__ import annotations

import html
import json
import re
from typing import Any

from rich.console import Console
from rich.table import Table

from hn_cli.models import Comment, Story, UserProfile

_TAG_RE = re.compile(r"<[^>]+>")


def clean_html(text: str) -> str:
    unescaped = html.unescape(text)
    return _TAG_RE.sub("", unescaped).strip()


def print_json(data: Any, console: Console) -> None:
    if hasattr(data, "to_dict"):
        payload = data.to_dict()
    elif isinstance(data, list) and data and hasattr(data[0], "to_dict"):
        payload = [item.to_dict() for item in data]
    else:
        payload = data
    console.print(json.dumps(payload, ensure_ascii=False, indent=2), markup=False)


def print_stories(title: str, stories: list[Story], console: Console) -> None:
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
            str(story.id),
            story.title,
            story.by,
            str(story.score),
            str(story.descendants),
            story.url or "",
        )
    console.print(table)


def _print_comment_tree(comment: Comment, console: Console, level: int = 0) -> None:
    prefix = "  " * level
    text = clean_html(comment.text)
    console.print(f"{prefix}- {comment.by}:")
    for line in text.splitlines() or [""]:
        console.print(f"{prefix}  {line}")
    for child in comment.children:
        _print_comment_tree(child, console, level + 1)


def print_comments(
    item: dict[str, Any],
    comments: list[Comment],
    _max_depth: int,
    console: Console,
) -> None:
    title = item.get("title") or f"Item {item.get('id')}"
    console.print(f"[bold]Comments for:[/bold] {title}")
    if not comments:
        console.print("No comments found.")
        return
    for comment in comments:
        _print_comment_tree(comment, console)


def print_user(profile: UserProfile, console: Console) -> None:
    console.print(f"[bold]User:[/bold] {profile.id}")
    console.print(f"Karma: {profile.karma}")
    console.print(f"Created: {profile.created}")
    if profile.about:
        console.print(f"About: {profile.about}")
    console.print(f"Submitted items: {profile.submitted_count}")
