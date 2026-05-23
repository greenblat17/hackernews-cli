import json
from pathlib import Path

import responses
from click.testing import CliRunner

from hn_cli.cli import main


BASE_URL = "https://hacker-news.firebaseio.com/v0"


def run_cli(args, env=None):
    runner = CliRunner()
    return runner.invoke(main, args, env=env or {})


@responses.activate
def test_top_command_prints_console_table():
    responses.add(responses.GET, f"{BASE_URL}/topstories.json", json=[1], status=200)
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/1.json",
        json={
            "id": 1,
            "title": "Story",
            "by": "alice",
            "score": 42,
            "descendants": 3,
            "url": "https://example.com",
        },
        status=200,
    )

    result = run_cli(["top", "--limit", "1"])

    assert result.exit_code == 0
    assert "Story" in result.output
    assert "alice" in result.output


@responses.activate
def test_top_command_prints_json():
    responses.add(responses.GET, f"{BASE_URL}/topstories.json", json=[1], status=200)
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/1.json",
        json={
            "id": 1,
            "title": "Story",
            "by": "alice",
            "score": 1,
            "descendants": 0,
        },
        status=200,
    )

    result = run_cli(["top", "--limit", "1", "--json"])

    assert result.exit_code == 0
    data = json.loads(result.output)
    assert data[0]["title"] == "Story"


def test_negative_limit_returns_error():
    result = run_cli(["top", "--limit", "-1"])

    assert result.exit_code != 0
    assert "--limit must be a positive integer" in result.output


def test_zero_depth_returns_error():
    result = run_cli(["comments", "123", "--depth", "0"])

    assert result.exit_code != 0
    assert "--depth must be a positive integer" in result.output


@responses.activate
def test_user_command_prints_profile():
    responses.add(
        responses.GET,
        f"{BASE_URL}/user/pg.json",
        json={"id": "pg", "karma": 100, "created": 1160418092, "submitted": [1, 2]},
        status=200,
    )

    result = run_cli(["user", "pg"])

    assert result.exit_code == 0
    assert "User:" in result.output
    assert "pg" in result.output
    assert "100" in result.output


@responses.activate
def test_user_not_found_returns_error():
    responses.add(
        responses.GET,
        f"{BASE_URL}/user/missing.json",
        body="null",
        content_type="application/json",
        status=200,
    )

    result = run_cli(["user", "missing"])

    assert result.exit_code != 0
    assert "was not found" in result.output


@responses.activate
def test_comments_command_prints_nested_comments():
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/10.json",
        json={"id": 10, "title": "Parent", "kids": [11]},
        status=200,
    )
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/11.json",
        json={"id": 11, "by": "bob", "text": "First", "kids": [12]},
        status=200,
    )
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/12.json",
        json={"id": 12, "by": "carol", "text": "Reply"},
        status=200,
    )

    result = run_cli(["comments", "10", "--limit", "3", "--depth", "2"])

    assert result.exit_code == 0
    assert "Parent" in result.output
    assert "bob" in result.output
    assert "carol" in result.output


def test_logging_file_is_created(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    result = run_cli(["top", "--limit", "-1"])

    assert result.exit_code != 0
    assert Path("logs/hn_cli.log").exists()
