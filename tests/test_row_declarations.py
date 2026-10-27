"""Two things a repository declares about its rows: which the game never shows,
and which repository a column's values are keys of."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.export import references as references_module
from idleonwikibot.core.export.references import check_references, references
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.never_shown import NeverShown
from idleonwikibot.repos._core.version import Version


class Pet(Model):
    name: DisplayText = column(0)
    power: Count = column(1)
    food: str = column(2, refers="FoodRepo")

    class Meta:
        width = 3


class Food(Model):
    name: str = column(0)

    class Meta:
        width = 1


class FoodRepo(Repository[Food]):
    sections = ("Foods",)

    def build(self) -> None:
        for raw in self.section():
            row = Food.from_row(raw)
            self.add(row.name, row)


class PetRepo(Repository[Pet]):
    sections = ("Pets",)
    never_shown = (NeverShown("name", "BRuh", "the breeding screen draws 31 of 32 rows"),)

    def build(self) -> None:
        for raw in self.section():
            row = Pet.from_row(raw)
            self.add(str(row.name), row)


def _version(tmp_path: Path, strict: bool = False) -> Version:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    pets = [["Frog", "1", "Apple"], ["BRuh", "9", "Apple"], ["Toad", "2", "Pear"]]
    (directory / "Pets.json").write_text(json.dumps(pets), encoding="utf-8")
    (directory / "Foods.json").write_text(json.dumps([["Apple"]]), encoding="utf-8")
    return Version("1.00", tmp_path, strict=strict)


def test_a_never_shown_row_is_left_out_of_both_views(tmp_path: Path) -> None:
    # Unlike a placeholder, which stays in the ordered view because the game
    # indexes past it, a row the game never shows has no index a player reaches.
    pets = PetRepo.load(_version(tmp_path))

    assert [str(one.name) for one in pets.as_list] == ["Frog", "Toad"]
    assert pets.get("BRuh") is None


def test_a_misspelt_never_shown_field_fails_rather_than_keeping_every_row() -> None:
    with pytest.raises(AttributeError):
        NeverShown("nmae", "BRuh", "reason").matches(Pet(name="BRuh", power=1, food="x"))


def test_refers_is_metadata_and_leaves_the_exported_row_alone() -> None:
    assert references(Pet) == {"food": "FoodRepo"}
    assert Pet(name="Frog", power=1, food="Apple").model_dump(by_alias=True) == {
        "name": "Frog",
        "power": 1,
        "food": "Apple",
    }


def test_a_value_that_is_not_a_key_of_the_named_repository_is_a_problem(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def by_name(name: str) -> type[Repository[Any]]:
        assert name == "FoodRepo"
        return FoodRepo

    monkeypatch.setattr(references_module, "by_name", by_name)
    version = _version(tmp_path)
    pets = PetRepo.load(version)

    assert check_references([pets]) == 2
    assert version.warnings == ["PetRepo.food: 1 value(s) are not keys of FoodRepo: 'Pear'"]


def test_an_unmatched_reference_raises_under_strict(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(references_module, "by_name", lambda name: FoodRepo)
    pets = PetRepo.load(_version(tmp_path, strict=True))

    with pytest.raises(ValueError, match="not keys of FoodRepo"):
        check_references([pets])
