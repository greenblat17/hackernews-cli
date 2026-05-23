import json

from rich.console import Console

from hn_cli.formatters import clean_html, print_json, print_stories
from hn_cli.models import Story


def test_print_json_outputs_valid_json():
    console = Console(record=True)
    print_json({"id": 1, "title": "Test"}, console)
    data = json.loads(console.export_text())
    assert data["title"] == "Test"


def test_print_stories_outputs_title():
    console = Console(record=True)
    stories = [
        Story(id=1, title="One", by="alice", score=10, descendants=2, url="https://x.com")
    ]
    print_stories("Top Hacker News stories", stories, console)
    output = console.export_text()
    assert "Top Hacker News stories" in output
    assert "One" in output


def test_clean_html_strips_tags():
    assert clean_html("<p>Hello</p>") == "Hello"
