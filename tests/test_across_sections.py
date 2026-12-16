"""Rows a ragged section holds side by side (``Across``), as joined strings (``Split``) or as runs of a flat
entry (``Chunks``): read by declaration, a short or malformed row reported and left out."""

from __future__ import annotations

from typing import Protocol

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, MaybeText, Numeric
from idleonwikibot.repos._core.across import Across, Chunks, Split
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.version import Version


class MakesBuild(Protocol):
    """``tmp_build``: a throwaway build of the sections named."""

    def __call__(self, **sections: object) -> Version: ...


class Jar(Model):
    index: Count
    description: DisplayText
    bar_image: Count | None


class Bonus(Model):
    index: Count
    value: Numeric = column(0)
    note: MaybeText = column(1)


class Pair(Model):
    index: Count
    description: DisplayText = column(0)
    value: Numeric = column(1)


class Jars(Repository[Jar]):
    jars = Across(Jar, "HolesInfo", position="index", description="JarDescriptions", bar_image="JarBarImages")
    place = Place("The Caverns")


class Bonuses(Repository[Bonus]):
    bonuses = Split(Bonus, "HolesInfo", "GambitBonuses", mark="|", position="index")
    place = Place("The Caverns")


class Pairs(Repository[Pair]):
    pairs = Chunks(Pair, "HolesInfo", "BellBonuss", position="index")
    place = Place("The Caverns")


def holes(**named: list[str]) -> list[list[str]]:
    """``HolesInfo`` with each named entry at its index, the rest empty."""
    at = {section_index("HolesInfo", name): rows for name, rows in named.items()}
    return [at.get(index, []) for index in range(max(at) + 1)]


def test_across_reads_each_field_from_its_entry_by_position(tmp_build: MakesBuild) -> None:
    version = tmp_build(HolesInfo=holes(JarDescriptions=["Holds_a_rupie", "Holds_an_opal"], JarBarImages=["7"]))
    repo = Jars(version)
    repo.build()
    assert [(one.index, str(one.description), one.bar_image) for one in repo.as_list] == [
        (0, "Holds a rupie", 7), (1, "Holds an opal", None)]


def test_split_reports_a_row_of_another_width(tmp_build: MakesBuild) -> None:
    version = tmp_build(HolesInfo=holes(GambitBonuses=["1|no", "2|Tap_me", "3|a|b"]))
    repo = Bonuses(version)
    repo.build()
    assert [(one.value, one.note) for one in repo.as_list] == [(1, None), (2, "Tap me")]
    assert any("row 2 has 3 fields, not 2" in one for one in version.warnings)


def test_chunks_reads_runs_and_reports_a_short_one(tmp_build: MakesBuild) -> None:
    version = tmp_build(HolesInfo=holes(BellBonuss=["+{%_FILL", "10", "+{%_EXP", "0.5", "+{%_LEFT"]))
    repo = Pairs(version)
    repo.build()
    assert [(one.index, one.value) for one in repo.as_list] == [(0, 10), (1, 0.5)]
    assert any("not runs of 2" in one for one in version.warnings)
