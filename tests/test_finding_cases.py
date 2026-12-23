"""The findings' case files: their short form of the game's code, and the slots that turn a bonus on."""

from __future__ import annotations

import pytest

from idleonwikibot.core.bonuses.finding_cases import (
    AskRow,
    CaseFile,
    CaseRow,
    Slots,
    questions,
    read_cases,
)
from idleonwikibot.core.bonuses.text_properties import Kind, Property
from idleonwikibot.core.extract.written_code import Fix, Written
from idleonwikibot.core.harness.loaded import SERVER, Change
from idleonwikibot.core.tools.checks.property_findings import CASES
from idleonwikibot.models.overrides.names.bonus_slots import (
    BonusSlot,
    BonusSlotsFile,
)
from idleonwikibot.repos._core.overrides.files import override_file

#: A bundle's three habits: an attribute, a cast and a named function.
SOURCE = (
    'm._customBlock_Sum=function(e){return c.asNumber(a.engine.getGameAttribute("Rift")[0])/125};'
    'q._customBlock_Two=function(){return m._customBlock_Sum(1)+c.asNumber(a.engine.getGameAttribute("Rift")[1])}'
)

SLOTS = Slots(
    [
        BonusSlot(name="vault", path=["UpgVault", "#"], evidence="read"),
        BonusSlot(name="bubble", path=["CauldronInfo", "#", "##"], evidence="read"),
        BonusSlot(name="achieve", path=["AchieveReg", "#"], on=-1, evidence="read"),
        BonusSlot(name="bits", path=["Gaming", 12], letters=True, evidence="read"),
    ],
    ["_", "a", "b"],
)


def test_the_short_form_is_written_in_the_builds_own_letters() -> None:
    written = Written(SOURCE)
    assert written.place("n($Rift[0])/125") == 'c.asNumber(a.engine.getGameAttribute("Rift")[0])/125'
    assert written.place("_Sum(1)") == "m._customBlock_Sum(1)"
    with pytest.raises(ValueError, match="no function Gone"):
        written.expand("_Gone(1)")
    with pytest.raises(ValueError, match="not in this build"):
        written.place("n($Rift[0])/100")


def test_a_fix_replaces_the_code_and_two_fixes_of_one_place_are_refused() -> None:
    written = Written(SOURCE)
    fix = Fix("n($Rift[0])/125", "n($Rift[0])/100")
    assert "[0])/100}" in written.fixed([fix])
    with pytest.raises(ValueError, match="an earlier fix"):
        written.fixed([fix, fix])


def test_a_slot_is_filled_from_its_words() -> None:
    assert SLOTS.changes("vault 39 100") == (Change(("UpgVault", 39), 100),)
    assert SLOTS.changes("bubble 3 20 1000", on=False) == (Change(("CauldronInfo", 3, 20), 0),)
    assert SLOTS.changes("achieve 5") == (Change(("AchieveReg", 5), -1),)
    assert SLOTS.changes("bits 2 1") == (Change(("Gaming", 12), "ba"),)
    with pytest.raises(ValueError, match="does not fill"):
        SLOTS.changes("vault 39")


def test_the_level_before_stands_in_for_an_empty_slot() -> None:
    case = SLOTS.case(CaseRow(ids=("1",), text="+5%", slot=("vault 1 5",), before=("vault 1 4",), measured=("x",), rule="FLAT", amount=5))
    assert case.without.changes == (Change(("UpgVault", 1), 4),)
    assert case.states == Property(Kind.FLAT, 5)


def test_every_case_names_a_question_and_fills_its_slots() -> None:
    file = read_cases(CASES)
    slots = Slots(override_file(BonusSlotsFile).slot, [str(one) for one in range(100)])
    for row in file.case:
        assert {name for name in (*row.measured, row.shown) if name} <= set(file.ask), row.ids
        slots.case(row)


def test_a_question_keeps_the_finished_totals_only_where_it_says_so() -> None:
    file = CaseFile(ask={"again": AskRow(code="n($Rift[0])/125"), "kept": AskRow(code="n($Rift[0])/125", kept=True)})
    kept, again = questions(file, ["again", "kept"], Written(SOURCE))
    assert again.fresh
    assert not kept.fresh


def test_a_change_to_the_servers_own_list_names_the_variable_and_the_place() -> None:
    assert Change((SERVER, "voteCat2", 0), 27).server_place == ("voteCat2", 0)
    assert Change(("Rift", 0), 60).server_place is None
