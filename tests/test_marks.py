"""The marks a description ships, and which of them a page can fill.

A description leaves a mark where the running game puts a number. Three things
have to hold, and each is easy to break without noticing: a mark nobody has
written a reading for must not acquire one, a reading written against the game's
own column must go on meaning the same mark after a page has cut the sentence
about, and a reading that covers a whole column must stop covering it the moment
the column grows rows it was not read against.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.bonuses import marks
from idleonwikibot.core.bonuses.text import MARKERS
from idleonwikibot.core.wiki.subjects.shared import says
from idleonwikibot.repos import overrides
from idleonwikibot.repos.misc.text_mark_readout_repo import TextMarkReadoutRepo
from idleonwikibot.repos.version import Version

#: Which column of the stand-in shop holds a row's sentence.
TEXT = 12

#: A stand-in shop. Fourteen columns, because that is the width the model
#: declares; only the name and the description are read here.
SHOP: list[list[str]] = [
    ["Nova_Blast"] + ["1"] * 11 + ["These_have_a_$%_chance_of_hitting!", "0"],
    ["Rope_Subsidy"] + ["1"] * 11 + ["Get_you_}x_more_amber_than_you_found!", "0"],
    ["Exalted_Find"] + ["1"] * 11 + ["A_1_in_$_chance._@_You've_found_#_so_far.", "0"],
]

#: A stand-in nested section: two chapters of two bonuses each, the shape
#: `SpelunkChapters` has.
CHAPTERS: list[list[list[str]]] = [
    [["+{%_Efficiency", "5", "0", "add"], ["}x_Total_POW", "4", "1000", "decayMulti"]],
    [["}x_Amber", "3", "3500", "decay"], ["+{_Stamina", "9", "0", "add"]],
]

READOUTS = """
[[section]]
name = "SpelunkUpg"
name_column = 0

[[section.readout]]
column = 12
row = 0
named = "Nova Blast"
mark = "$"
occurrence = 1
says = "(20 + {)"
from = "TOT[38] = 20 + TOT[38]"

[[section.readout]]
column = 12
row = 1
named = "Rope Subsidy"
mark = "}"
occurrence = 1
unsayable = "no rule reads this upgrade anywhere"
from = "searched every rule; there is none"

[[section]]
name = "SpelunkChapters"
depth = 2

[[section.reading]]
column = 0
mark = "}"
presentation = "the bonus's own curve, written as a multiplier"
from = "ChapterBonus(t, i) is the row's own curve and nothing else"
covers = 2
"""


def _built(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, written: str
) -> Iterator[TextMarkReadoutRepo]:
    """A `TextMarkReadoutRepo` over the stand-in sections and one written override."""
    from conftest import fake_overrides

    fake = fake_overrides(
        tmp_path, copy=("placeholders",), write={"readouts": written}
    )
    monkeypatch.setattr("idleonwikibot.repos.overrides.OVERRIDES_DIR", fake)
    overrides.forget_everything_read()

    directory = tmp_path / "sections" / "1.21"
    directory.mkdir(parents=True)
    (directory / "SpelunkUpg.json").write_text(json.dumps(SHOP), encoding="utf-8")
    (directory / "SpelunkChapters.json").write_text(
        json.dumps(CHAPTERS), encoding="utf-8"
    )
    built = TextMarkReadoutRepo.load(Version("1.21", tmp_path / "sections"))
    assert isinstance(built, TextMarkReadoutRepo)
    yield built
    overrides.forget_everything_read()


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Iterator[TextMarkReadoutRepo]:
    yield from _built(tmp_path, monkeypatch, READOUTS)


def _problems(repo: TextMarkReadoutRepo) -> list[str]:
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


def test_one_list_of_marks_and_not_two() -> None:
    # `text.py` kept its own string of markers for stripping a line before
    # matching it, and it fell one character out of step -- `#`, which the game
    # writes 52 times in the fields that state an effect. A mark left in is a
    # mark that goes on to match as if it were a word.
    assert set(MARKERS) == set(marks.VOCABULARY)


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


def test_a_reading_is_kept_with_the_row_it_was_written_for(repo: TextMarkReadoutRepo) -> None:
    assert _problems(repo) == []
    assert repo.says("SpelunkUpg", TEXT, "0") == {("$", 1): "(20 + {)"}


def test_an_unsayable_reading_fills_nothing(repo: TextMarkReadoutRepo) -> None:
    # Recorded, and still not published as a number. The difference between a
    # row somebody has settled as unsayable and a row nobody has read is a fact
    # about the file, not something a page prints differently.
    assert repo.says("SpelunkUpg", TEXT, "1") == {}
    held = repo.require("SpelunkUpg[1][12]")
    assert held.readings[0].value
    assert held.readings[0].verdict == "unsayable"


def test_a_row_with_no_entry_says_nothing(repo: TextMarkReadoutRepo) -> None:
    assert repo.says("SpelunkUpg", TEXT, "2") == {}


def test_a_column_reading_reaches_every_row_of_that_column(
    repo: TextMarkReadoutRepo,
) -> None:
    # One reading for the column, and the nested address finds the rows. Written
    # once rather than per row: `SummonUPG` would otherwise need the same
    # sentence twenty-six times, and a real difference would hide in it.
    assert repo.says("SpelunkChapters", 0, "0:1") == {("}", 1): "}"}
    assert repo.says("SpelunkChapters", 0, "1:0") == {("}", 1): "}"}


def test_a_presentation_mark_is_left_for_the_page(repo: TextMarkReadoutRepo) -> None:
    # The number is in the row's own columns, so the mark stays exactly where it
    # is and the page writes it -- as `{` always is. Resolving it to a
    # placeholder would take a number the page does have and hide it.
    said = marks.fill("}x Total POW", repo.says("SpelunkChapters", 0, "0:1"))
    assert said == "}x Total POW"


def test_a_column_reading_stops_covering_a_column_that_grew(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # `covers` is counted, not taken on trust. A patch that adds rows carrying
    # the mark is exactly the moment somebody has to read the new rows, and a
    # reading that quietly stretched over them would be an unchecked guess about
    # rows nobody has seen.
    grown = READOUTS.replace("covers = 2", "covers = 1")
    built = next(_built(tmp_path, monkeypatch, grown))
    assert built.says("SpelunkChapters", 0, "0:1") == {}
    assert any("may not reach the new ones" in one for one in _problems(built))


def test_a_column_reading_covers_an_older_capture_with_fewer_rows(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # `covers` is the newest capture's count. An older one with fewer rows
    # carrying the mark has no row the reading fails to reach; refusing it
    # would report the newest count as a problem on every earlier capture.
    newer = READOUTS.replace("covers = 2", "covers = 3")
    built = next(_built(tmp_path, monkeypatch, newer))
    assert built.says("SpelunkChapters", 0, "0:1") != {}
    assert not any("may not reach" in one for one in _problems(built))
    # What is published is this capture's count, not the declaration's: an
    # older capture does not claim a row it never shipped.
    covers = [one.covers for each in built.as_list for one in each.readings if one.covers]
    assert covers == [2]


def test_a_renamed_row_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The game inserts rows mid-table. An entry addressing only the position
    # would go on publishing upgrade 0's reading against whatever now sits at 0,
    # which is a wrong number that looks exactly like a right one.
    moved = READOUTS.replace('named = "Nova Blast"', 'named = "Nova Blastt"')
    built = next(_built(tmp_path, monkeypatch, moved))
    assert built.says("SpelunkUpg", TEXT, "0") == {}
    assert any("the section's order has moved" in one for one in _problems(built))


def test_an_entry_for_a_mark_the_row_no_longer_has_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    stale = READOUTS.replace("occurrence = 1\nsays", "occurrence = 2\nsays")
    built = next(_built(tmp_path, monkeypatch, stale))
    assert built.says("SpelunkUpg", TEXT, "0") == {}
    assert any("has been rewritten" in one for one in _problems(built))


def test_a_value_for_the_readers_own_tally_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Into the shop's own block: a sub-table appended to the file would belong
    # to whichever section happened to be declared last.
    claimed = READOUTS.replace(
        '\n[[section]]\nname = "SpelunkChapters"',
        '\n[[section.readout]]\ncolumn = 12\nrow = 2\nnamed = "Exalted Find"\n'
        'mark = "#"\noccurrence = 1\nsays = "{"\nfrom = "invented"\n'
        '\n[[section]]\nname = "SpelunkChapters"',
    )
    built = next(_built(tmp_path, monkeypatch, claimed))
    assert built.says("SpelunkUpg", TEXT, "2") == {}
    assert any("no page can carry one" in one for one in _problems(built))


def test_an_entry_with_no_quoted_expression_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # An entry without the game's own words beside it is somebody's memory of
    # what the game does, and there is no way to check it later.
    bare = READOUTS.replace('from = "TOT[38] = 20 + TOT[38]"', 'from = ""')
    built = next(_built(tmp_path, monkeypatch, bare))
    assert built.says("SpelunkUpg", TEXT, "0") == {}
    assert any("no evidence quoted" in one for one in _problems(built))


def test_an_entry_that_both_says_and_refuses_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    both = READOUTS.replace(
        'says = "(20 + {)"', 'says = "(20 + {)"\nunsayable = "and also not"'
    )
    built = next(_built(tmp_path, monkeypatch, both))
    assert built.says("SpelunkUpg", TEXT, "0") == {}
    assert any("carries exactly one of" in one for one in _problems(built))


def test_a_section_the_repository_does_not_declare_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The file is addressed by section name and the repository declares which
    # sections it loads. A section written here and not there would be read out
    # of a version that never loaded it.
    other = READOUTS.replace('name = "SpelunkUpg"', 'name = "NotASection"')
    built = next(_built(tmp_path, monkeypatch, other))
    assert not any(one.section == "NotASection" for one in built.as_list)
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
    built: Any = TextMarkReadoutRepo.load(Version("1.00", tmp_path / "sections"))
    assert built.as_list == []
    assert _problems(built) == []
    overrides.forget_everything_read()


# ----------------------------------------------------------------------
# What a page is told, and what it is spared
# ----------------------------------------------------------------------


def test_a_clause_only_about_the_reader_is_split_off() -> None:
    # "You've found # of these so far" is a readout of the reader's own save and
    # says nothing on a page. It is split off rather than dropped, so every word
    # the game wrote is still published.
    said, readout = says("Objects drop a thing. @ You've found # so far")
    assert said == "Objects drop a thing."
    assert readout == "You've found # so far"


def test_a_trailing_clause_only_about_the_reader_goes_too() -> None:
    said, readout = says(
        "+{% POW. Increased for every Manic Depth, which is currently ^!"
    )
    assert said == "+{% POW. Increased for every Manic Depth"
    assert readout == "which is currently ^!"


def test_a_clause_that_also_holds_a_sayable_mark_stays_whole() -> None:
    # `$` is a number a page sometimes has, so the clause is about the upgrade
    # and not about the reader. Splitting on the `#` beside it would take a real
    # sentence off the page.
    whole = "the best tool you've unlocked, which is the $ that does #x Damage!"
    assert says(whole)[0] == whole


def test_a_description_that_is_all_readout_is_kept() -> None:
    # A row whose only sentence is about the reader still has to say something.
    # Splitting every part of it off would leave the page an empty cell.
    only = "You've found # of these so far."
    assert says(only)[0] == only
