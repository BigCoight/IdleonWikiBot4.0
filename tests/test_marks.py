"""The marks a description ships, and which of them a page can fill.

A description leaves a mark where the running game puts a number. Two things
have to hold, and both are easy to break without noticing: a mark nobody has
written a reading for must not acquire one, and a reading written against the
game's own column must go on meaning the same mark after a page has cut the
sentence about.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.bonuses import marks
from idleonwikibot.repos import overrides
from idleonwikibot.repos.misc.readout_repo import ReadoutRepo
from idleonwikibot.repos.version import Version

#: A stand-in shop. Fourteen columns, because that is the width the model
#: declares; only the name and the description are read here.
SHOP: list[list[str]] = [
    ["Nova_Blast"] + ["1"] * 11 + ["These_have_a_$%_chance_of_hitting!", "0"],
    ["Rope_Subsidy"] + ["1"] * 11 + ["Get_you_}x_more_amber_than_you_found!", "0"],
    ["Exalted_Find"] + ["1"] * 11 + ["A_1_in_$_chance._@_You've_found_#_so_far.", "0"],
]

READOUTS = """
[[section]]
name = "SpelunkUpg"
name_column = 0
text_column = 12

[[section.readout]]
row = 0
named = "Nova Blast"
mark = "$"
occurrence = 1
says = "(20 + {)"
from = "TOT[38] = 20 + TOT[38]"

[[section.readout]]
row = 1
named = "Rope Subsidy"
mark = "}"
occurrence = 1
unsayable = "no rule reads this upgrade anywhere"
from = "searched every rule; there is none"
"""


def _built(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, written: str
) -> Iterator[ReadoutRepo]:
    """A `ReadoutRepo` over :data:`SHOP` and one written override file."""
    from conftest import fake_overrides

    fake = fake_overrides(
        tmp_path, copy=("placeholders",), write={"readouts": written}
    )
    monkeypatch.setattr("idleonwikibot.repos.overrides.OVERRIDES_DIR", fake)
    overrides.forget_everything_read()

    directory = tmp_path / "sections" / "1.21"
    directory.mkdir(parents=True)
    (directory / "SpelunkUpg.json").write_text(json.dumps(SHOP), encoding="utf-8")
    built = ReadoutRepo.load(Version("1.21", tmp_path / "sections"))
    assert isinstance(built, ReadoutRepo)
    yield built
    overrides.forget_everything_read()


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[ReadoutRepo]:
    yield from _built(tmp_path, monkeypatch, READOUTS)


def _problems(repo: ReadoutRepo) -> list[str]:
    return list(repo.version.warnings)


# ----------------------------------------------------------------------
# The vocabulary
# ----------------------------------------------------------------------


def test_every_mark_says_what_it_stands_for() -> None:
    for sign, mark in marks.VOCABULARY.items():
        assert mark.sign == sign
        assert mark.stands_for.strip()


def test_the_readers_own_tally_is_never_sayable() -> None:
    # "You have ^ Discoveries" and "You've found # of these so far" are counts
    # of the reader's own. A page carries no reader, so an entry that made one
    # sayable would be publishing a number about nobody.
    assert not marks.VOCABULARY["^"].sayable
    assert not marks.VOCABULARY["#"].sayable


def test_the_per_level_bonus_is_left_for_the_page() -> None:
    # `{` is presentation: the wiki writes it '''(N/Lvl)''' and a terminal does
    # not. Filling it here would decide that for every consumer at once.
    assert "{" not in marks.READOUTS
    assert marks.fill("+{% Damage", {}) == "+{% Damage"


# ----------------------------------------------------------------------
# Addressing
# ----------------------------------------------------------------------


def test_a_mark_with_no_reading_is_marked_rather_than_guessed() -> None:
    said = marks.fill("a 1 in $ chance @ found # so far", {})
    assert said == f"a 1 in {marks.UNSAYABLE} chance @ found {marks.UNSAYABLE} so far"


def test_the_placeholder_does_not_collide_with_the_games_own_x() -> None:
    # This is the whole reason the placeholder is not `x`: the game writes `x`
    # after a multiplier itself, so `x` here printed "xx more amber" and a
    # reader could not tell the placeholder from the word.
    assert "xx" not in marks.fill("get you }x more amber", {})


def test_occurrences_are_counted_per_mark() -> None:
    assert marks.readings("$ ~ $ #") == [("$", 1), ("~", 1), ("$", 2), ("#", 1)]


def test_filling_with_the_marks_themselves_changes_nothing() -> None:
    # Addressing has to be reversible or a caller that addresses a sentence,
    # cuts it up and resolves it has quietly rewritten the half it kept.
    text = "a $ and a } and a ~ and a { and an @"
    itself = {(mark, at): mark for mark, at in marks.readings(text)}
    assert marks.fill(text, itself) == text


def test_an_address_survives_a_clause_being_dropped() -> None:
    # The property the override file rests on. The entry names the *second* `$`
    # of the game's own column; a page that drops the clause between the two
    # must not hand the second one the first one's reading.
    text = "first $ @ (you have ^ of them) @ second $"
    addressed = marks.address(text)
    kept = " @ ".join(
        part for part in addressed.split(" @ ") if not part.startswith("(")
    )
    said = marks.resolve(kept, {("$", 2): "SECOND"})
    assert said == f"first {marks.UNSAYABLE} @ second SECOND"


# ----------------------------------------------------------------------
# The repository
# ----------------------------------------------------------------------


def test_a_reading_is_kept_with_the_row_it_was_written_for(repo: ReadoutRepo) -> None:
    assert _problems(repo) == []
    assert repo.says("SpelunkUpg", 0) == {("$", 1): "(20 + {)"}


def test_an_unsayable_reading_fills_nothing(repo: ReadoutRepo) -> None:
    # Recorded, and still not published as a number. The difference between a
    # row somebody has settled as unsayable and a row nobody has read is a fact
    # about the file, not something a page prints differently.
    assert repo.says("SpelunkUpg", 1) == {}
    held = repo.require("SpelunkUpg 1")
    assert held.readings[0].unsayable
    assert not held.readings[0].says


def test_a_row_with_no_entry_says_nothing(repo: ReadoutRepo) -> None:
    assert repo.says("SpelunkUpg", 2) == {}


def test_a_renamed_row_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The game inserts rows mid-table. An entry addressing only the position
    # would go on publishing upgrade 0's reading against whatever now sits at 0,
    # which is a wrong number that looks exactly like a right one.
    moved = READOUTS.replace('named = "Nova Blast"', 'named = "Nova Blastt"')
    built = next(_built(tmp_path, monkeypatch, moved))
    assert built.says("SpelunkUpg", 0) == {}
    assert any("the section's order has moved" in one for one in _problems(built))


def test_an_entry_for_a_mark_the_row_no_longer_has_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stale = READOUTS.replace("occurrence = 1\nsays", "occurrence = 2\nsays")
    built = next(_built(tmp_path, monkeypatch, stale))
    assert built.says("SpelunkUpg", 0) == {}
    assert any("has been rewritten" in one for one in _problems(built))


def test_a_value_for_the_readers_own_tally_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    claimed = READOUTS + (
        '\n[[section.readout]]\nrow = 2\nnamed = "Exalted Find"\nmark = "#"\n'
        'occurrence = 1\nsays = "{"\nfrom = "invented"\n'
    )
    built = next(_built(tmp_path, monkeypatch, claimed))
    assert built.says("SpelunkUpg", 2) == {}
    assert any("no page can carry one" in one for one in _problems(built))


def test_an_entry_with_no_quoted_expression_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # An entry without the game's own words beside it is somebody's memory of
    # what the game does, and there is no way to check it later.
    bare = READOUTS.replace('from = "TOT[38] = 20 + TOT[38]"', 'from = ""')
    built = next(_built(tmp_path, monkeypatch, bare))
    assert built.says("SpelunkUpg", 0) == {}
    assert any("no bundle expression quoted" in one for one in _problems(built))


def test_an_entry_that_both_says_and_refuses_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    both = READOUTS.replace(
        'says = "(20 + {)"', 'says = "(20 + {)"\nunsayable = "and also not"'
    )
    built = next(_built(tmp_path, monkeypatch, both))
    assert built.says("SpelunkUpg", 0) == {}
    assert any("and not both or neither" in one for one in _problems(built))


def test_a_section_the_repository_does_not_declare_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The file is addressed by section name and the repository declares which
    # sections it loads. A section written here and not there would be read out
    # of a version that never loaded it.
    other = READOUTS.replace('name = "SpelunkUpg"', 'name = "TalentDescriptions"')
    built = next(_built(tmp_path, monkeypatch, other))
    assert built.as_list == []
    assert any("does not declare in `sections`" in one for one in _problems(built))


def test_a_version_without_the_section_builds_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Spelunking arrived in 1.21. A repository that raised on every capture
    # before it would take every other repository depending on it down too.
    from conftest import fake_overrides

    fake = fake_overrides(
        tmp_path, copy=("placeholders",), write={"readouts": READOUTS}
    )
    monkeypatch.setattr("idleonwikibot.repos.overrides.OVERRIDES_DIR", fake)
    overrides.forget_everything_read()
    (tmp_path / "sections" / "1.00").mkdir(parents=True)
    built: Any = ReadoutRepo.load(Version("1.00", tmp_path / "sections"))
    assert built.as_list == []
    assert _problems(built) == []
    overrides.forget_everything_read()
