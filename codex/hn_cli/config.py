"""Configuration loading for HackerNews CLI."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


DEFAULT_API_BASE_URL = "https://hacker-news.firebaseio.com/v0"


@dataclass(frozen=True)
class Config:
    api_base_url: str = DEFAULT_API_BASE_URL
    default_limit: int = 10
    request_timeout: float = 10.0
    log_level: str = "INFO"


def _get_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def _get_float(name: str, default: float) -> float:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return float(value)
    except ValueError:
        return default


def load_config() -> Config:
    load_dotenv()
    return Config(
        api_base_url=os.getenv("HN_API_BASE_URL", DEFAULT_API_BASE_URL).rstrip("/"),
        default_limit=_get_int("HN_DEFAULT_LIMIT", 10),
        request_timeout=_get_float("HN_REQUEST_TIMEOUT", 10.0),
        log_level=os.getenv("HN_LOG_LEVEL", "INFO").upper(),
    )
