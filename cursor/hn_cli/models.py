"""Data models for Hacker News API responses."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Optional


@dataclass
class Story:
    id: int
    title: str
    by: str
    score: int
    descendants: int
    url: Optional[str] = None

    @classmethod
    def from_api(cls, data: dict[str, Any]) -> Story:
        return cls(
            id=int(data.get("id", 0)),
            title=str(data.get("title", "")),
            by=str(data.get("by", "")),
            score=int(data.get("score", 0)),
            descendants=int(data.get("descendants", 0)),
            url=data.get("url"),
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "by": self.by,
            "score": self.score,
            "descendants": self.descendants,
            "url": self.url,
        }


@dataclass
class UserProfile:
    id: str
    karma: int
    created: str
    about: str
    submitted_count: int

    @classmethod
    def from_api(cls, data: dict[str, Any]) -> UserProfile:
        created_ts = data.get("created")
        if isinstance(created_ts, (int, float)):
            created = datetime.fromtimestamp(created_ts, tz=timezone.utc).strftime(
                "%Y-%m-%d"
            )
        else:
            created = ""

        submitted = data.get("submitted") or []
        return cls(
            id=str(data.get("id", "")),
            karma=int(data.get("karma", 0)),
            created=created,
            about=str(data.get("about") or ""),
            submitted_count=len(submitted) if isinstance(submitted, list) else 0,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "karma": self.karma,
            "created": self.created,
            "about": self.about,
            "submitted_count": self.submitted_count,
        }


@dataclass
class Comment:
    id: int
    by: str
    text: str
    depth: int
    children: list[Comment] = field(default_factory=list)

    @classmethod
    def from_api(cls, data: dict[str, Any], depth: int = 1) -> Comment:
        return cls(
            id=int(data.get("id", 0)),
            by=str(data.get("by", "")),
            text=str(data.get("text") or ""),
            depth=depth,
            children=[],
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "by": self.by,
            "text": self.text,
            "depth": self.depth,
            "children": [child.to_dict() for child in self.children],
        }
