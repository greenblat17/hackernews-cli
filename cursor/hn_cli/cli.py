"""Command line interface for HackerNews CLI."""

from __future__ import annotations

import logging
from typing import Callable, Optional

import click
from rich.console import Console

from hn_cli.api import HackerNewsClient
from hn_cli.config import Config, load_config
from hn_cli.errors import HNCLIError, ValidationError
from hn_cli.formatters import print_comments, print_json, print_stories, print_user
from hn_cli.logging_config import setup_logging

console = Console()
logger = logging.getLogger("hn_cli.cli")

CATEGORIES = {
    "top": ("topstories", "Top Hacker News stories"),
    "new": ("newstories", "New Hacker News stories"),
    "best": ("beststories", "Best Hacker News stories"),
    "ask": ("askstories", "Ask HN stories"),
    "show": ("showstories", "Show HN stories"),
}


def validate_limit(limit: int) -> None:
    if limit <= 0:
        raise ValidationError("--limit must be a positive integer.")


def validate_depth(depth: int) -> None:
    if depth <= 0:
        raise ValidationError("--depth must be a positive integer.")


def make_client(config: Config) -> HackerNewsClient:
    return HackerNewsClient(config.api_base_url, config.request_timeout)


def handle_error(error: HNCLIError) -> None:
    logger.error("%s", error)
    raise click.ClickException(str(error)) from error


@click.group()
@click.pass_context
def main(ctx: click.Context) -> None:
    """Read Hacker News stories, comments, and users from the terminal."""
    config = load_config()
    setup_logging(config.log_level)
    ctx.obj = {"config": config, "client": make_client(config)}


def story_command(command_name: str) -> Callable:
    category, title = CATEGORIES[command_name]

    @click.command(name=command_name)
    @click.option("--limit", default=None, type=int, help="Number of stories to show.")
    @click.option("--json", "as_json", is_flag=True, help="Print result as JSON.")
    @click.pass_context
    def command(ctx: click.Context, limit: Optional[int], as_json: bool) -> None:
        config: Config = ctx.obj["config"]
        client: HackerNewsClient = ctx.obj["client"]
        effective_limit = config.default_limit if limit is None else limit
        try:
            validate_limit(effective_limit)
            stories = client.get_stories(category, effective_limit)
        except HNCLIError as error:
            handle_error(error)
        if as_json:
            print_json(stories, console)
        else:
            print_stories(title, stories, console)

    return command


for name in CATEGORIES:
    main.add_command(story_command(name))


@main.command()
@click.argument("item_id", type=int)
@click.option("--limit", default=None, type=int, help="Maximum comments to show.")
@click.option("--depth", default=1, type=int, help="Comment nesting depth.")
@click.option("--json", "as_json", is_flag=True, help="Print result as JSON.")
@click.pass_context
def comments(
    ctx: click.Context,
    item_id: int,
    limit: Optional[int],
    depth: int,
    as_json: bool,
) -> None:
    """Show comments for a Hacker News item."""
    config: Config = ctx.obj["config"]
    client: HackerNewsClient = ctx.obj["client"]
    effective_limit = config.default_limit if limit is None else limit
    try:
        validate_limit(effective_limit)
        validate_depth(depth)
        item, loaded_comments = client.get_comments(item_id, effective_limit, depth)
    except HNCLIError as error:
        handle_error(error)
    if as_json:
        print_json(
            {
                "item": item,
                "comments": [c.to_dict() for c in loaded_comments],
            },
            console,
        )
    else:
        print_comments(item, loaded_comments, depth, console)


@main.command()
@click.argument("username", type=str)
@click.option("--json", "as_json", is_flag=True, help="Print result as JSON.")
@click.pass_context
def user(ctx: click.Context, username: str, as_json: bool) -> None:
    """Show a Hacker News user profile."""
    client: HackerNewsClient = ctx.obj["client"]
    try:
        profile = client.get_user(username)
    except HNCLIError as error:
        handle_error(error)
    if as_json:
        print_json(profile, console)
    else:
        print_user(profile, console)


if __name__ == "__main__":
    main()
