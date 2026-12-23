"""A bonus's evidence: where the readable code reads its term, the code around the read, and what is listed apart."""

from __future__ import annotations

import pytest

from idleonwikibot.core.bonuses.code_excerpt import excerpt
from idleonwikibot.core.bonuses.evidence import Standing, evidence_book
from idleonwikibot.core.bonuses.evidence_pages import pages, unjudged, unnamed_page
from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.game_code import GameCode, reads_a_row, written_term
from idleonwikibot.core.bonuses.mark_fills import MarkFills, fill_code
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.bonuses.unlinked_rows import Unlinked, level_list
from idleonwikibot.core.bonuses.unread_rows import Unnamed
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant


@pytest.mark.parametrize("term", [
    Term("call", "RoyalG", ("ArmoryUpgBonus", 39, 0)), Term("call", "Block", (None, -1, 0.5)),
    Term("table", "AlchBubbles", ("Y12",)), Term("save", "Tasks", (2, 4)), Term("call", "CritChance"),
])
def test_a_written_term_reads_back_as_itself(term: Term) -> None:
    assert written_term(str(term)) == term


def test_a_worn_total_is_read_as_its_table() -> None:
    assert written_term("TotalStatsDN[STR]") == Term("table", "TotalStatsDN")


CODE = GameCode({
    "Exp.Research": 'return (1 + (Talent(1, 85 = SOME (NAME)) + EtcBonus("108" = % EXP)) / 100) * cache.DNSM.AlchBubbles.Y12',
    "Exp.Other": 'return Talent(1, 8) + Exp("Research", 0) + cache.DNSM.AlchBubbles.Y1 + save.Tasks[2 = Merits][4]',
}, frozenset({"Exp.Other"}))


@pytest.mark.parametrize(("term", "places"), [
    (Term("call", "GetTalentNumber", (1, 85)), ["Exp.Research"]), (Term("call", "GetTalentNumber", (1, 8)), ["Exp.Other"]),
    (Term("call", "EtcBonuses", ("108",)), ["Exp.Research"]), (Term("table", "AlchBubbles", ("Y12",)), ["Exp.Research"]),
    (Term("save", "Tasks", (2, 4)), ["Exp.Other"]), (Term("call", "GetTalentNumber", (None, 8)), ["Exp.Other"]),
    (Term("call", "GetTalentNumber", (2, 85)), []),
])
def test_a_term_is_found_by_its_page_name_past_the_names_beside_its_arguments(term: Term, places: list[str]) -> None:
    assert [one.place for one in CODE.reads(term)] == places


def test_a_rule_is_read_where_it_is_called_by_its_key() -> None:
    assert [(one.place, one.handler) for one in CODE.reads_of_rule("Exp.Research")] == [("Exp.Other", True)]


def _around(text: str, read: str) -> str:
    return excerpt(text, text.index(read), text.index(read) + len(read))


def test_a_long_sum_keeps_the_read_and_what_encloses_it_and_counts_the_rest() -> None:
    others = " + (".join(f'Some("OtherBonus", {at}, 0)' for at in range(20))
    shown = _around(f"return (1 + ({others} + (min(50, Read(1)) + Last(2)" + ")" * 20 + ") / 100) * Speed(3)", "Read(1)")
    assert "…21 other terms… + min(50, »Read(1)«)) / 100) * Speed(3)" in shown and "OtherBonus" not in shown


def test_the_tests_a_read_runs_in_and_the_statements_that_read_its_value_are_shown() -> None:
    text = "if first:\n    a = 1\nif owned:\n    x = Read(1) / 100\n    y = 2\n    return floor(1 + x)"
    assert _around(text, "Read(1)") == "if owned:\n    x = »Read(1)« / 100\n    return floor(1 + »x«)"


def _entry(key: str, text: str) -> BonusEntry:
    return BonusEntry.given(_grant(key, text).bonus, BonusFace(text=text))


def _grant(key: str, text: str, term: str = "Read(1)") -> StatBonusGrant:
    return StatBonusGrant(repository="OneRepo", key=key, name=key, term=term, text=text, stacks=["added"])


def test_bonuses_of_the_same_words_and_reads_are_one_reading_and_the_rest_is_listed_apart() -> None:
    held = [("Hat", "25% Loot"), ("Boots", "10% Loot"), ("Ring", ""), ("Lost", "5% Luck")]
    grants = [_grant(key, text, "Gone(1)" if key == "Lost" else "Read(1)") for key, text in held]
    book = evidence_book([StatBonus(id="Loot.Loot", name="Loot", grants=grants)], [_entry(*one) for one in held],
                         GameCode({"Loot.Loot": "return 1 + Read(1) / 100"}), Formulas(rules={}), {})
    assert book.counts() == {Standing.READ: (2, 1), Standing.NO_CODE: (1, 1), Standing.NO_WORDS: (1, 1)}
    page = pages(book)["OneRepo"]
    assert "Same words and reads: Boots: 10% Loot" in page and "return 1 + »Read(1)« / 100" in page
    listed = unjudged(book)
    assert "Lost: 5% Luck" in listed and "Ring" in listed and "Hat" not in listed


def test_a_row_no_call_names_is_shown_with_the_loops_that_may_reach_it() -> None:
    code = GameCode({"Loop": 'x = Sushi("Upg", i, 0)', "Named": 'y = Sushi("Upg", 22, 0)'})
    rows = [Unnamed("OneRepo", "Fee", "{ Bucks", "Sushi", "Upg"), Unnamed("OneRepo", "Slot", "A new slot", "Sushi", "Upg")]
    page = unnamed_page(rows, code)
    assert "Fee: { Bucks" in page and "in Loop" in page and "Named" not in page and "Slot" not in page


def test_a_system_s_level_list_is_the_one_its_value_rule_indexes_by_an_input() -> None:
    assert level_list("x = save.Sailing[3][floor(i)] * CustomLists.ArtifactInfo[floor(i)][3] + save.Cards[1]") == ("Sailing", (3,))
    assert level_list("save.A[1][t] + save.B[2][t]") is None and level_list("save.A[1][2]") is None


def test_a_row_no_stat_names_is_judged_from_its_level_s_reads_and_left_out_where_the_code_has_none() -> None:
    code = GameCode({"Afk.Research": "return min(6, round(save.Sailing[3][36]))"})
    held = [Unlinked("OneRepo", "Pearl", "+{% Research AFK gains", (Term("call", "Sailing", ("ArtifactBonus", 36)), Term("save", "Sailing", (3, 36)))),
            Unlinked("OneRepo", "Coin", "+{% Coins", (Term("save", "Sailing", (3, 37)),))]
    book = evidence_book([], [], code, Formulas(rules={}), {}, held)
    assert [one.first.key for one in book.readings] == ["Pearl"]
    assert "return min(6, round(»save.Sailing[3][36]«))" in pages(book)["OneRepo"]


SCREEN = GameCode({
    "Shop.Bonus": "return save.Shop[2][floor(t)] * CustomLists.ShopUpg[floor(t)][3]",
    "Screen.draw": "\n".join([
        "this._DT1 = str(CustomLists.ShopUpg[floor(this._DN)][5])",
        "this._DN2 = 5",
        'if this._DN == 7:', '    this._DT1 = replace(this._DT1, "$", str(Shop("Total", 0)))',
        "this._DN3 = Shop(\"Bonus\", this._DN, 0)",
        'this._DT1 = replace(this._DT1, "}", str(this._DN3))',
    ]),
    "Screen.other": 'this._DT1 = replace(this._DT1, "}", str(Other(1)))',
}, frozenset({"Screen.draw", "Screen.other"}))


@pytest.mark.parametrize(("row", "marks"), [(7, ['"$"', '"}"']), (3, ['"}"'])])
def test_a_mark_is_filled_by_its_row_s_own_code_then_its_system_s(row: int, marks: list[str]) -> None:
    found = MarkFills(SCREEN).of([Term("call", "Shop", ("Bonus", row))])
    assert [SCREEN.texts[one.place][one.start:one.end] for one in found] == marks
    assert "this._DN3 = Shop" in fill_code(SCREEN.texts, found[-1]) and "this._DN2" not in fill_code(SCREEN.texts, found[-1])


def test_the_later_statements_that_limit_a_value_are_shown_past_the_first() -> None:
    text = "\n".join(["x = Read(1)", *(f"y{at} = x" for at in range(4)), "x = 100 + pow(x - 100, 0.8)", "z = pow(x, 2)"])
    shown = _around(text, "Read(1)")
    assert "x = 100 + pow(x - 100, 0.8)" in shown and "z = " not in shown


@pytest.mark.parametrize(("code", "kept"), [
    (b'x._customBlock_Sailing("ArtifactBonus",9,1)', True), (b"x._customBlock_Sailing(e,9)", False),
    (b'x._customBlock_Sailing("ArtifactBonus",9,1)+a.engine.getGameAttribute("CustomLists")', False),
])
def test_an_event_that_reads_a_row_by_number_and_no_table_is_evidence_too(code: bytes, kept: bool) -> None:
    assert reads_a_row(code) is kept
