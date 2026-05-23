"""Hacker News API client."""

from __future__ import annotations

import logging
from typing import Any

import requests

from hn_cli.errors import APIError, NotFoundError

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

    def get_item(self, item_id: int) -> dict[str, Any]:
        data = self._get(f"item/{item_id}.json")
        if data is None:
            raise NotFoundError(f"Hacker News item with ID {item_id} was not found.")
        if not isinstance(data, dict):
            raise APIError("Hacker News API returned unexpected item format.")
        return data

    def get_user(self, username: str) -> dict[str, Any]:
        data = self._get(f"user/{username}.json")
        if data is None:
            raise NotFoundError(f"Hacker News user '{username}' was not found.")
        if not isinstance(data, dict):
            raise APIError("Hacker News API returned unexpected user format.")
        return data

    def get_stories(self, category: str, limit: int) -> list[dict[str, Any]]:
        ids = self.get_story_ids(category)
        stories: list[dict[str, Any]] = []
        for item_id in ids[:limit]:
            try:
                stories.append(self.get_item(item_id))
            except NotFoundError:
                logger.warning("Story %s was not found and will be skipped.", item_id)
        return stories

    def get_comments(
        self,
        item_id: int,
        limit: int,
        depth: int,
    ) -> tuple[dict[str, Any], list[dict[str, Any]]]:
        item = self.get_item(item_id)
        comment_ids = item.get("kids") or []
        comments: list[dict[str, Any]] = []
        for comment_id in comment_ids:
            if len(comments) >= limit:
                break
            comments.extend(self._get_comment_tree(comment_id, depth, limit - len(comments)))
        return item, comments

    def _get_comment_tree(
        self,
        comment_id: int,
        depth: int,
        remaining: int,
    ) -> list[dict[str, Any]]:
        if depth <= 0 or remaining <= 0:
            return []
        try:
            comment = self.get_item(comment_id)
        except NotFoundError:
            logger.warning("Comment %s was not found and will be skipped.", comment_id)
            return []

        comment["_depth"] = depth
        result = [comment]
        for child_id in (comment.get("kids") or []):
            if len(result) >= remaining:
                break
            result.extend(
                self._get_comment_tree(child_id, depth - 1, remaining - len(result))
            )
        return result
