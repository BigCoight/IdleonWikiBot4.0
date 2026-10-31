"""A joined view: a primary's rows with a view's, joined by a pattern over the primary's fields, never exported."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.combined import Join
from idleonwikibot.repos._core.joined_view import JoinedView
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.world_2.arcade.arcade_shop import COST_TO_MAX


class Held(Model):
    repository: str
    key: str


class Pictured(Model):
    file: str


class HeldView(View[Held]):
    sections = ()
    place = Place("Test")
    source = "derived"

    def build(self) -> None:
        self.add("a", Held(repository="StatueRepo", key="0"))
        self.add("b", Held(repository="StampRepo", key="3"))


class PicturedView(View[Pictured]):
    sections = ()
    place = Place("Test")
    source = "derived"

    def build(self) -> None:
        self.add("StatueRepo|0", Pictured(file="Power Statue.png"))


class HeldPictureRow(Held):
    file: str | None = None


class HeldPictures(JoinedView[HeldPictureRow]):
    primary = HeldView
    joins = (Join(PicturedView, on="{repository}|{key}"),)


def test_a_view_joins_by_a_pattern_over_the_primary_fields(tmp_path: Path) -> None:
    (tmp_path / "1.00").mkdir()
    rows = Loader.for_version(Version("1.00", tmp_path)).get(HeldPictures)
    assert [(row.key, row.file) for row in rows.as_list] == [("0", "Power Statue.png"), ("3", None)]


def test_a_joined_view_is_never_exported() -> None:
    assert HeldPictures not in all_repositories()


def _ruled() -> type[JoinedView[HeldPictureRow]]:
    class Ruled(JoinedView[HeldPictureRow]):
        primary = HeldView
        joins = (Join(COST_TO_MAX, into="file"),)

    return Ruled


def test_a_joined_view_refuses_a_rule() -> None:
    with pytest.raises(TypeError, match="joins rows, not rules"):
        _ruled()
