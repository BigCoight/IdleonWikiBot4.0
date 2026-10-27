"""A talent book is filed on the talent the game gives, read through its tab slot.

The book's number is a slot in `TalentOrder`, not a talent id, and the two
agree for most slots -- so the tests here give slots and talents that differ,
and an answer read off the number alone fails them.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.talents.talent_book_library.talent_book import (
    TalentBook,
    TalentBooks,
    book_level,
    book_slot,
)
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.talents.talent_book_library.talent_book_repo import (
    TalentBookRepo,
)

BuildVersion = Callable[..., Version]

#: The sections every dependency needs to load, empty.
EMPTY: dict[str, Any] = {
    "MonsterDrops": {},
    "scripts.MonsterDefinitions": {},
    "DropTables": {},
    "MapName": [],
    "MapDispName": [],
    "MapDetails": [],
    "MapAFKtarget": [],
    "scripts.CustomMaps": {},
    "TalentEnhDisp": {},
}


def _talents(names: list[str]) -> dict[str, Any]:
    return {
        "TalentIconNames": names,
        "TalentDescriptions": [[[name.lower()], [], ["+{ x"]] for name in names],
    }


def _grant(code: str, **fields: Any) -> dict[str, Any]:
    return {
        "item": "TalentBook1",
        "prefix": "",
        "low": None,
        "high": None,
        "quantity": None,
        "call": "_customBlock_DropSomething",
        "module": "scripts.ActorEvents_1",
        "route": "_event_KILL",
        "bundle": "",
        "code": code,
        "code_tail": "",
        "code_low": None,
        "code_high": None,
        "code_chosen": False,
        "code_chosen_from": "",
        **fields,
    }


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        for name, payload in {**EMPTY, "RANDOlist": [], **sections}.items():
            directory.joinpath(f"{name}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
        return Version("1.00", tmp_path)

    return make


def _books(version: Version) -> dict[str, list[TalentBook]]:
    repo: TalentBookRepo = TalentBookRepo.load(version)
    return {one.name: one.books for one in repo.as_list}


def test_a_code_names_its_slot_and_its_level() -> None:
    assert (book_slot("3615100"), book_level("3615100")) == (615, 100)
    assert (book_slot("36481"), book_level("36481")) == (648, 1)
    assert (book_slot("11"), book_level("11")) == (1, None)


def test_a_head_too_short_for_its_width_names_no_slot() -> None:
    # "3" is the head of a code whose talent is chosen when the game runs. Reading
    # a slot out of it would file a shop's books under talent 0.
    assert book_slot("3") is None
    assert book_level("3") is None
    assert book_slot("") is None


def test_a_book_is_filed_on_the_talent_its_slot_holds(build: BuildVersion) -> None:
    # Slot 1 holds talent 2. Filing the book on talent 1 is the mistake that puts
    # Cash Money's drops on Bored To Death.
    version = build(
        **_talents(["FIST_OF_RAGE", "LUCKY_CLOVER", "CASH_MONEY"]),
        TalentOrder=["0", "2", "1"],
        _grants=[_grant("1150")],
    )
    books = _books(version)
    assert list(books) == ["Cash Money"]
    assert [(one.kind, one.low, one.high) for one in books["Cash Money"]] == [
        (SourceKind.Code, 50, 50)
    ]


def test_a_computed_level_keeps_the_range_the_code_states(build: BuildVersion) -> None:
    version = build(
        **_talents(["FIST_OF_RAGE", "LUCKY_CLOVER"]),
        TalentOrder=["0", "1"],
        _grants=[_grant("11", code_low=20, code_high=100)],
    )
    assert [(one.low, one.high) for one in _books(version)["Lucky Clover"]] == [(20, 100)]


def test_a_level_the_code_does_not_bound_is_left_absent(build: BuildVersion) -> None:
    # An admitted gap: a level guessed from nothing reads as the game's number.
    version = build(
        **_talents(["FIST_OF_RAGE", "LUCKY_CLOVER"]),
        TalentOrder=["0", "1"],
        _grants=[_grant("11")],
    )
    assert [(one.low, one.high) for one in _books(version)["Lucky Clover"]] == [
        (None, None)
    ]


def test_a_chosen_talent_is_left_to_the_route_that_reads_its_list(
    build: BuildVersion,
) -> None:
    version = build(
        **_talents(["FIST_OF_RAGE", "LUCKY_CLOVER"]),
        TalentOrder=["0", "1"],
        _grants=[
            _grant(
                "1", code_tail="101", code_chosen=True, code_chosen_from="RANDOlist[44]"
            )
        ],
    )
    assert _books(version) == {}


def test_a_code_naming_no_slot_is_reported_not_filed(build: BuildVersion) -> None:
    version = build(
        **_talents(["FIST_OF_RAGE"]), TalentOrder=["0"], _grants=[_grant("19")]
    )
    assert _books(version) == {}
    assert any("names no talent" in one for one in version.warnings)


def _flurbo(build: BuildVersion, display: str) -> Version:
    """A Flurbo Shop selling three books, the first for the talent in slot 636.

    Three because the game's list holds three here: a shop selling a different
    number of books than its list names is refused whole.
    """
    names = [f"T{at}" for at in range(639)]
    names[636] = "SUPERSOURCE"
    order = [str(at) for at in range(639)]
    lists: list[list[str]] = [[] for _ in range(45)]
    lists[44] = ["636", "638", "633"]
    return build(
        **_talents(names),
        TalentOrder=order,
        RANDOlist=lists,
        DungFlurboShop=[
            ["TalentBook1", "15", "0", display, "Gives you this book."],
            ["TalentBook1", "50", "1", "T638_Talent", "Gives you this book."],
            ["TalentBook1", "80", "1", "T633_Talent", "Gives you this book."],
        ],
        _grants=[
            _grant(
                "3",
                code_low=4,
                code_high=100,
                code_chosen=True,
                code_chosen_from="RANDOlist[44]",
                module="scripts.ActorEvents_498",
                route="_event_4",
            ),
            _grant(
                "3",
                code_tail="101",
                code_chosen=True,
                code_chosen_from="RANDOlist[44]",
                module="scripts.ActorEvents_498",
                route="_event_4",
            ),
        ],
    )


def test_a_flurbo_book_takes_its_talent_from_the_list_and_its_levels_from_the_purchase(
    build: BuildVersion,
) -> None:
    # The shop's own text says "between 1 and 100"; the purchase gives 4 to 100
    # and, rarely, 101. The code is the witness, so the highest level is 101.
    books = _books(_flurbo(build, "Supersource_Talent"))["Supersource"]
    assert sorted((one.low, one.high, one.cost) for one in books) == [
        (4, 100, 15),
        (101, 101, 15),
    ]
    assert TalentBooks(talent=636, name="Supersource", books=books).max_level == 101


def test_a_flurbo_row_the_list_disagrees_with_is_refused(build: BuildVersion) -> None:
    version = _flurbo(build, "Mega_Crit_Talent")
    shelf = _books(version)
    assert "Supersource" not in shelf
    assert "T638" in shelf
    assert any("Mega Crit Talent" in one for one in version.warnings)


def test_the_highest_level_is_the_highest_any_book_gives() -> None:
    books = [
        TalentBook(kind=SourceKind.Quest, low=50, high=50),
        TalentBook(kind=SourceKind.Code, low=151, high=204),
        TalentBook(kind=SourceKind.Code),
    ]
    assert TalentBooks(talent=621, name="Tick Tock", books=books).max_level == 204
    assert (
        TalentBooks(
            talent=1, name="None Known", books=[TalentBook(kind=SourceKind.Code)]
        ).max_level
        is None
    )
