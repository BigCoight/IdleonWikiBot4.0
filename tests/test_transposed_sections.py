"""Four sections are stored the other way up, and their marks are read too.

An ordinary section is a list of rows and a row is a list of columns, so column
12 says the same thing on every row. `NinjaInfo`, `Research`, `Spelunky` and
`EmperorBon` are a list of **purposes**, each purpose a whole table of
sentences, so there is no column to key a reading on and the unit a reading
covers is the purpose.

**The 39 upright sections must not move.** That is the property task A105 built
its counts for, and it is what makes adding four more safe.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest
from conftest import NOT_EXTRACTED

from idleonwikibot.models.misc.text_mark_readout import MarkVerdict, TextMarkReadout
from idleonwikibot.repos.misc.text_mark_readout_repo import TextMarkReadoutRepo
from idleonwikibot.repos.overrides import load
from idleonwikibot.repos.version import Version

#: The build every count below is measured on.
BUILD = "1.21"

#: The four, and what each carries. Measured on 1.21: 20 purposes, 151 marks.
TRANSPOSED = {"NinjaInfo": 43, "Research": 62, "Spelunky": 39, "EmperorBon": 7}

#: What the 39 upright sections carry, unchanged from what task A105 settled.
UPRIGHT_MARKS = 681


def _marks(held: list[TextMarkReadout]) -> int:
    """How many of the game's marks a set of readings accounts for.

    A reading that covers a column or a purpose carries the count it covers; one
    written for a single row covers exactly the one mark it addresses and
    carries no count, which is why a bare sum of `covers` is 16 short.
    """
    return sum(
        max(int(one.covers), 1) for each in held for one in each.readings
    )


def _blocks() -> list[dict[str, Any]]:
    blocks: list[dict[str, Any]] = load("readouts").get("section", [])
    return blocks


def test_exactly_four_sections_say_they_are_stored_the_other_way_up() -> None:
    named = {
        str(block["name"]) for block in _blocks() if block.get("transposed", False)
    }
    assert named == set(TRANSPOSED)


def test_a_transposed_reading_addresses_a_purpose_and_never_a_column() -> None:
    # "Column 33" is not a column of anything in one of these. An entry writing
    # `column` here would be counted against every row of every purpose at
    # once, which is a number nobody can check.
    for block in _blocks():
        readings = list(block.get("reading", []))
        if block.get("transposed", False):
            assert readings and all("index" in one for one in readings), block["name"]
            assert not any("column" in one for one in readings), block["name"]
        else:
            assert not any("index" in one for one in readings), block["name"]


def test_every_mark_in_a_transposed_section_is_settled(
    extracted: Callable[[str], Version],
) -> None:
    version = extracted(BUILD)
    repo = TextMarkReadoutRepo.load(version)
    counted = dict.fromkeys(TRANSPOSED, 0)
    for held in repo.as_list:
        if held.section in counted:
            counted[held.section] += _marks([held])
    assert counted == TRANSPOSED


def test_no_mark_in_a_transposed_section_can_be_said_from_its_own_row(
    extracted: Callable[[str], Version],
) -> None:
    """The structural finding, not a gap in the file.

    In an upright section a row is a list of columns, so a `}` can be a number
    sitting three columns along -- which is what `presentation` means. A
    transposed row **is** the sentence: there is no row of numbers beside it to
    point at, so nothing here can ever be `says` or `presentation`. An entry
    claiming otherwise is reading a number out of a string.
    """
    repo = TextMarkReadoutRepo.load(extracted(BUILD))
    for held in repo.as_list:
        if held.section not in TRANSPOSED:
            continue
        for one in held.readings:
            assert one.verdict is MarkVerdict.Unsayable, held.at


def test_the_thirty_nine_upright_sections_have_not_moved(
    extracted: Callable[[str], Version],
) -> None:
    # The check task A105 built for exactly this. 681 marks over 39 sections,
    # and adding four transposed ones must not touch one of them.
    repo = TextMarkReadoutRepo.load(extracted(BUILD))
    upright = [held for held in repo.as_list if held.section not in TRANSPOSED]
    assert len({held.section for held in upright}) == 39
    assert _marks(upright) == UPRIGHT_MARKS


@pytest.mark.parametrize("label", [BUILD, "1.20d"])
def test_no_transposed_reading_is_refused_on_either_build(
    label: str, extracted: Callable[[str], Version]
) -> None:
    # `covers` is checked against the build, so a section that grew refuses the
    # reading and says so. Both builds are clean for these four; the one
    # complaint 1.20d raises is an upright section, and is not this task's.
    version = extracted(label)
    TextMarkReadoutRepo.load(version)
    for warning in version.warnings:
        assert not any(name in warning for name in TRANSPOSED), warning


def test_a_section_with_no_entry_renders_as_it_does_today(
    extracted: Callable[[str], Version],
) -> None:
    # Adding the first entry for a section cannot change any other, which is
    # what makes this file safe to extend one block at a time.
    repo = TextMarkReadoutRepo.load(extracted(BUILD))
    assert repo.says("TalentDescriptions", 0, "9999:0") == {}


def test_a_build_this_checkout_has_not_extracted_is_skipped() -> None:
    # The fixture skips rather than fails, so a fresh worktree reports nothing
    # about a build it does not hold. Named here so the reason is greppable.
    assert "{label}" in NOT_EXTRACTED
