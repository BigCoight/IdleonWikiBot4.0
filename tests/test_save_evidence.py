"""What four saves can say about a slot, and what they are not allowed to say.

Hand-built saves throughout. The point of most of these tests is a rule about
*evidence* -- a zero proves nothing, a string is never printed, a refutation is
judged on the newest save -- and each of those is easier to state, and far
easier to read later, on two made-up numbers than on the real account's.
"""

from __future__ import annotations

import datetime as dt
from typing import Any

from idleonwikibot.core.save.evidence import (
    Corpus,
    Reading,
    describe,
    shape_of,
    words,
)
from idleonwikibot.core.save.state import SaveState


def save(values: dict[str, Any]) -> SaveState:
    return SaveState(
        dict(values),
        [
            {
                "key": key,
                "attribute": key,
                "path": "",
                "kind": "addSaveEntryList",
                "suffix": "",
            }
            for key in values
        ],
    )


def corpus(*snapshots: dict[str, Any], rows: dict[str, int] | None = None) -> Corpus:
    """Snapshots oldest first, dated a month apart."""
    when = dt.datetime(2026, 1, 1, tzinfo=dt.UTC)
    return Corpus(
        [
            (save(one), Reading(when + dt.timedelta(days=30 * n), 100 + n, True, None))
            for n, one in enumerate(snapshots)
        ],
        rows or {},
    )


def test_a_number_is_printed_in_full_and_a_string_never_is() -> None:
    # Some string slots carry other players' account names and nothing tells
    # them apart from the rest by looking, so the rule is about the type and not
    # about the value.
    assert describe(4.5) == "4.5"
    assert describe("0,11999,SomeAccountName") == "text, 23 characters"
    assert describe([1, 2, 3]) == "list, 3 entries"


def test_a_slot_that_moves_is_reported_as_moving() -> None:
    found = corpus({"X": [1]}, {"X": [2]}).evidence("X", (0,))
    assert found.moved
    assert found.reached == 2


def test_a_slot_at_zero_everywhere_is_not_thereby_a_flag() -> None:
    # One account. A zero is content nobody here has reached as readily as it is
    # a switch that is off, and `always_zero` exists so a report can count those
    # rather than print them as evidence.
    found = corpus({"X": [0]}, {"X": [0]}).evidence("X", (0,))
    assert found.always_zero
    assert not found.moved


def test_a_slot_no_save_reaches_says_which_kind_of_nothing_it_is() -> None:
    found = corpus({"X": [1]}).evidence("Y", (0,))
    assert found.reached == 0
    assert found.newest.why == "no such attribute in this save"
    assert found.shape == "unreadable"


def test_the_shape_comes_from_the_newest_save() -> None:
    # The oldest committed save was served GameVERSION 111 against the newest's
    # 136. A slot may not have been the same slot, so the shape a refutation
    # rests on is read off the newest and nothing else.
    found = corpus({"X": ["text"]}, {"X": [7]}).evidence("X", (0,))
    assert found.shape == "number"


def test_a_length_match_needs_the_names_to_agree_as_well() -> None:
    # Decision 24: a size coincidence is not evidence. 78 of the 96 save slots
    # holding a list are the same size as some shipped section, and six share a
    # word with one.
    found = corpus({"Summon": [list(range(82))]}, rows={"SummonUPG": 82}).evidence(
        "Summon", (0,)
    )
    assert found.matches == ("SummonUPG",)
    other = corpus({"Spelunk": [list(range(82))]}, rows={"SummonUPG": 82}).evidence(
        "Spelunk", (0,)
    )
    assert other.matches == ()


def test_a_word_every_section_uses_is_not_agreement() -> None:
    # `TotemInfo` and `RefineryInfo` are not related by both being information,
    # and without this the correlation column paired them. A word under four
    # letters is dropped for the same reason, which is why `BugInfo` reduces to
    # nothing and never matches at all.
    assert words("TotemInfo") == {"totem"}
    assert not words("RefineryInfo") & words("TotemInfo")
    assert words("GuildTasks") & words("GuildBonuses") == {"guild"}
    assert words("BugInfo") == set()


def test_a_zero_or_one_is_a_shape_of_its_own() -> None:
    # A flag claim is refuted by a value that is not 0 or 1, so those two have
    # to be distinguishable from any other number.
    assert shape_of(1) == "0 or 1"
    assert shape_of(45) == "number"
    assert shape_of("x") == "text"
