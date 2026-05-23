import pytest
import responses

from hn_cli.api import HackerNewsClient
from hn_cli.errors import APIError, NotFoundError


BASE_URL = "https://hacker-news.firebaseio.com/v0"


@responses.activate
def test_get_top_story_ids():
    responses.add(
        responses.GET,
        f"{BASE_URL}/topstories.json",
        json=[1, 2, 3],
        status=200,
    )
    client = HackerNewsClient(BASE_URL)

    assert client.get_story_ids("topstories") == [1, 2, 3]


@responses.activate
def test_get_new_story_ids():
    responses.add(
        responses.GET,
        f"{BASE_URL}/newstories.json",
        json=[4, 5],
        status=200,
    )
    client = HackerNewsClient(BASE_URL)

    assert client.get_story_ids("newstories") == [4, 5]


@responses.activate
def test_get_item_by_id():
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/123.json",
        json={"id": 123, "title": "Example", "type": "story"},
        status=200,
    )
    client = HackerNewsClient(BASE_URL)

    assert client.get_item_raw(123)["title"] == "Example"


@responses.activate
def test_get_item_not_found():
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/999.json",
        body="null",
        content_type="application/json",
        status=200,
    )
    client = HackerNewsClient(BASE_URL)

    with pytest.raises(NotFoundError):
        client.get_item_raw(999)


@responses.activate
def test_get_user_profile():
    responses.add(
        responses.GET,
        f"{BASE_URL}/user/pg.json",
        json={"id": "pg", "karma": 100, "submitted": [1, 2]},
        status=200,
    )
    client = HackerNewsClient(BASE_URL)

    profile = client.get_user("pg")
    assert profile.karma == 100
    assert profile.id == "pg"


@responses.activate
def test_get_user_not_found():
    responses.add(
        responses.GET,
        f"{BASE_URL}/user/missing.json",
        body="null",
        content_type="application/json",
        status=200,
    )
    client = HackerNewsClient(BASE_URL)

    with pytest.raises(NotFoundError):
        client.get_user("missing")


@responses.activate
def test_get_stories_respects_limit():
    responses.add(
        responses.GET,
        f"{BASE_URL}/topstories.json",
        json=[1, 2, 3],
        status=200,
    )
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/1.json",
        json={"id": 1, "title": "One", "by": "a", "score": 1, "descendants": 0},
        status=200,
    )
    responses.add(
        responses.GET,
        f"{BASE_URL}/item/2.json",
        json={"id": 2, "title": "Two", "by": "b", "score": 2, "descendants": 0},
        status=200,
    )
    client = HackerNewsClient(BASE_URL)

    stories = client.get_stories("topstories", 2)

    assert [story.id for story in stories] == [1, 2]
    assert len(responses.calls) == 3


@responses.activate
def test_api_error_on_http_failure():
    responses.add(
        responses.GET,
        f"{BASE_URL}/topstories.json",
        json={"error": "server error"},
        status=500,
    )
    client = HackerNewsClient(BASE_URL)

    with pytest.raises(APIError):
        client.get_story_ids("topstories")
