"""A top-level list of rows (`d.Listed`): its rows in the repository's order, its counts under ``_generated``."""

from __future__ import annotations

from typing import Protocol

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo


class Build(Protocol):
    """``tmp_build``: a throwaway build of the sections named."""

    def __call__(self, **sections: object) -> Version: ...


class Maps(d.Subject):
    """A page listing the maps, counted three ways."""

    maps = d.Listed(MapNameRepo, counts={"maps": None, "named": "name", "all": MapNameRepo})


def test_a_listed_block_publishes_its_rows_and_counts(tmp_build: Build) -> None:
    build = tmp_build(MapName=["Spore_Meadows", "Froggy_Fields", "Z"], MapDispName=["Spore_Meadows", "Froggy_Fields", "Z"])
    page = Maps(Source.for_version(build), build.version).payload()
    assert list(page) == ["_generated", "maps"]
    rows = page["maps"]
    assert isinstance(rows, list)
    first = rows[0]
    assert isinstance(first, dict)
    assert first["name"] == "Spore Meadows"
    generated = page["_generated"]
    assert isinstance(generated, dict)
    assert (generated["maps"], generated["all"]) == (len(rows), len(rows))
