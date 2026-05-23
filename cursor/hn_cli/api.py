"""Hacker News API client."""

from __future__ import annotations

import logging
from typing import Any

import requests

from hn_cli.errors import APIError, NotFoundError
from hn_cli.models import Comment, Story, UserProfile

logger = logging.getLogger("hn_cli.api")


class HackerNewsClient:
    def __init__(self, base_url: str, timeout: float = 10.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _get(self, path: str) -> Any:
        url = f"{self.base_url}/{path.lstrip('/')}"
        logger.debug("GET %s", url)
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.Timeout as exc:
            logger.error("Request timed out: %s", url)
            raise APIError("Hacker News API request timed out.") from exc
        except requests.RequestException as exc:
            logger.error("Request failed: %s: %s", url, exc)
            raise APIError("Failed to connect to Hacker News API.") from exc

        try:
            return response.json()
        except ValueError as exc:
            logger.error("Invalid JSON response from %s", url)
            raise APIError("Hacker News API returned invalid JSON.") from exc

    def get_story_ids(self, category: str) -> list[int]:
        data = self._get(f"{category}.json")
        if not isinstance(data, list):
            raise APIError("Hacker News API returned unexpected story list format.")
        return data

    def get_item_raw(self, item_id: int) -> dict[str, Any]:
        data = self._get(f"item/{item_id}.json")
        if data is None:
            raise NotFoundError(f"Hacker News item with ID {item_id} was not found.")
        if not isinstance(data, dict):
            raise APIError("Hacker News API returned unexpected item format.")
        return data

    def get_user_raw(self, username: str) -> dict[str, Any]:
        data = self._get(f"user/{username}.json")
        if data is None:
            raise NotFoundError(
                f"Hacker News user '{username}' was not found."
            )
        if not isinstance(data, dict):
            raise APIError("Hacker News API returned unexpected user format.")
        return data

    def get_stories(self, category: str, limit: int) -> list[Story]:
        ids = self.get_story_ids(category)
        stories: list[Story] = []
        for item_id in ids[:limit]:
            try:
                raw = self.get_item_raw(item_id)
                stories.append(Story.from_api(raw))
            except NotFoundError:
                logger.warning("Story %s was not found and will be skipped.", item_id)
        return stories

    def get_user(self, username: str) -> UserProfile:
        return UserProfile.from_api(self.get_user_raw(username))

    def get_comments(
        self,
        item_id: int,
        limit: int,
        depth: int,
    ) -> tuple[dict[str, Any], list[Comment]]:
        item = self.get_item_raw(item_id)
        comment_ids = item.get("kids") or []
        comments: list[Comment] = []
        loaded_count = 0
        for comment_id in comment_ids:
            if loaded_count >= limit:
                break
            comment, count = self._load_comment_tree(
                comment_id, depth, limit - loaded_count
            )
            if comment is not None:
                comments.append(comment)
                loaded_count += count
        return item, comments

    def _load_comment_tree(
        self,
        comment_id: int,
        depth: int,
        remaining: int,
    ) -> tuple[Comment | None, int]:
        if depth <= 0 or remaining <= 0:
            return None, 0

        try:
            raw = self.get_item_raw(comment_id)
        except NotFoundError:
            logger.warning("Comment %s was not found and will be skipped.", comment_id)
            return None, 0

        comment = Comment.from_api(raw, depth=depth)
        loaded = 1
        child_ids = raw.get("kids") or []

        for child_id in child_ids:
            if loaded >= remaining:
                break
            child, child_count = self._load_comment_tree(
                child_id, depth - 1, remaining - loaded
            )
            if child is not None:
                comment.children.append(child)
                loaded += child_count

        return comment, loaded
