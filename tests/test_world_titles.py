"""A world is named by places.toml; the wiki's older titles stand only where world_titles.toml gives one."""

from __future__ import annotations

import pytest

from idleonwikibot.core.wiki import world_titles
from idleonwikibot.repos._core.places import world_names


def test_every_world_is_named_by_places() -> None:
    names = world_names()
    assert [world_titles.world_name(at + 1) for at in range(len(names))] == list(names)
    assert world_titles.world_name(len(names) + 1) == f"World {len(names) + 1}"


def test_a_title_stands_only_where_the_file_gives_one(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(world_titles, "load", lambda _stem: {"world": [{"number": 2, "title": "Older Title"}]})
    assert world_titles.world_title(2) == "Older Title"
    assert world_titles.world_title(1) == world_titles.world_name(1)
