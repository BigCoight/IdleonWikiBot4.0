"""A declared section reads its rows into models before a repository works on them."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.plain_values import Numbers, Texts
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import rows_of
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos._core.version import Version


def _build(tmp_path: Path, **sections: Json) -> Version:
    """A throwaway build holding ``sections``."""
    folder = tmp_path / "1.00"
    folder.mkdir(parents=True, exist_ok=True)
    for name, payload in sections.items():
        folder.joinpath(f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
    return Version("1.00", tmp_path)


class _Upgrade(Model):
    name: str = column(0)
    cost: int = column(1)


class _Named(Model):
    name: str


class _Tiered(Model):
    name: str = column(0)
    tier: int
    index: int


class _Tiers(Repository[_Tiered]):
    tiers = Section(_Tiered, "Tiers", position="index", start=1, group="tier", grouped=True)

    def build(self) -> None:
        for group in self.tiers:
            for row in group.rows.values():
                self.add(f"{group.position}:{row.name}", row)


class _Upgrades(Repository[_Upgrade]):
    upgrades = Section(_Upgrade, "Upgrades")
    order = Section(Numbers, "Ragged", entry=1, one=True)
    classes = Section(Texts, "ClassNames", one=True)
    named = Section(_Named, "Named", optional=True, keyed=True)
    later = Section(Texts, "Later", one=True, optional=True)
    unshipped = Section(Texts, "Ragged", entry=5, one=True, optional=True)
    pair = Section(Numbers, "Ragged", entries=(1, 0))
    short = Section(Numbers, "Ragged", entries=(0, 5))

    def build(self) -> None:
        for index, row in self.upgrades.items():
            self.add(str(index), row)


def test_rows_become_models_and_a_row_that_does_not_fit_is_reported(tmp_path: Path) -> None:
    version = _build(tmp_path, Upgrades=[["Speed", 3], ["Broken", "lots"], ["Luck", 5]], Ragged=[[], ["2", 7]], ClassNames=["Beginner"])
    repo = _Upgrades.load(version)
    assert [one.name for one in repo.as_list] == ["Speed", "Luck"]
    assert repo.require("2").cost == 5
    assert any(problem.startswith("Upgrades row 1:") for problem in version.warnings)


def test_an_entry_and_plain_values_read_as_one_model(tmp_path: Path) -> None:
    repo = _Upgrades.load(_build(tmp_path, Upgrades=[], Ragged=[[], ["2", 7]], ClassNames=["Beginner", "Warrior"]))
    assert repo.order.values == [2.0, 7.0]
    assert repo.classes.values == ["Beginner", "Warrior"]
    assert [one.values for one in repo.pair or []] == [[2.0, 7.0], []]
    assert repo.short is None
    assert [row.name for row in rows_of(repo.version, _Upgrade, "Upgrades").values()] == []


def test_an_optional_section_a_build_lacks_reads_empty(tmp_path: Path) -> None:
    repo = _Upgrades.load(_build(tmp_path, Upgrades=[], Ragged=[], ClassNames=[]))
    assert repo.named == {}
    assert repo.later is None
    assert repo.unshipped is None


def test_a_required_section_is_one_the_repository_reads() -> None:
    assert {"Upgrades", "Ragged", "ClassNames"} <= set(_Upgrades.sections)
    assert "Named" not in _Upgrades.sections


def test_a_section_reshaped_by_a_patch_is_refused(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="Upgrades is dict where a list is read"):
        _Upgrades.load(_build(tmp_path, Upgrades={"a": 1}, Ragged=[], ClassNames=[]))


def test_grouped_rows_carry_their_group_and_position_and_a_bad_row_leaves_its_group(tmp_path: Path) -> None:
    version = _build(tmp_path, Tiers=[[["Crit"], []], [["Luck"]]])
    repo = _Tiers.load(version)
    assert [(group.position, list(group.rows)) for group in repo.tiers] == [(0, [0]), (1, [0])]
    assert (repo.require("1:Luck").tier, repo.require("1:Luck").index) == (1, 1)
    assert any(problem.startswith("Tiers[0] row 1:") for problem in version.warnings)
