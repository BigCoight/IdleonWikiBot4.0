"""What the talent data page says of a talent's picture and books."""

from __future__ import annotations

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models.talents.talent_book_library.talent_book import (
    TalentBook,
    TalentBooks,
)
from idleonwikibot.subjects.talents.talent import _book, _books, pictures


def test_a_renamed_picture_points_at_the_file_the_wiki_holds() -> None:
    # The wiki capitalises after an apostrophe. Without the entry the card
    # shows a broken file where the wiki already has the picture.
    assert pictures()["Teleki'net'ic Logs"] == "Teleki'Net'Ic_Logs.png"


def test_a_book_row_leaves_out_what_its_source_does_not_have() -> None:
    quest = TalentBook(
        kind=SourceKind.Quest,
        name="The Impossible Task",
        giver="Glumlee",
        low=40,
        high=40,
    )
    assert _book(quest) == {
        "kind": "Quest",
        "name": "The Impossible Task",
        "giver": "Glumlee",
        "low": 40,
        "high": 40,
    }


def test_a_talent_with_no_book_carries_no_max_level() -> None:
    # A maximum the game does not give is not written as one.
    assert _books(None) == {}


def test_the_max_level_is_the_highest_book() -> None:
    shelf = TalentBooks(
        talent=621,
        name="Tick Tock",
        books=[
            TalentBook(kind=SourceKind.Code, name="The alchemy shop", low=151, high=204),
        ],
    )
    assert _books(shelf)["maxLevel"] == 204
