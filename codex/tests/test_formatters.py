import json

from rich.console import Console

from hn_cli.formatters import print_json, print_stories


def test_print_json_outputs_valid_json():
    console = Console(record=True, width=120)

    print_json({"title": "Story"}, console)

    assert json.loads(console.export_text())["title"] == "Story"


def test_print_stories_outputs_title():
    console = Console(record=True, width=120)

    print_stories("Top stories", [{"id": 1, "title": "Story"}], console)
    output = console.export_text()

    assert "Top stories" in output
    assert "Story" in output
