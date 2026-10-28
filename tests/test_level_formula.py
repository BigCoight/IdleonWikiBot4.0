"""A rule written as a calculator formula: game functions written out, joined tests settled,
a row's text fields named, tests of two numbers worked out (small fixtures)."""

from __future__ import annotations

import math

from idleonwikibot.core.wiki.cost_formula import at, folded
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.repos._core.rule_text import level_formula

#: The game's base-10 logarithm, as the bundle writes it.
GET_LOG = GameRule(name="getLOG", inputs=("e",), statements=(), expression="Math.log(Math.max(e,1))/2.30259")


def test_a_game_function_is_written_out_as_its_own_body() -> None:
    formula = level_formula('k._customBlock_getLOG(c.asNumber(a.engine.getGameAttribute("Divinity")[24]))',
                            {"Divinity[24]": "divinityPts"}, helpers={"getLOG": GET_LOG})
    assert math.isclose(at(folded(formula), 0, {"divinityPts": 1e15}), 15 / 2.30259 * math.log(10))
    assert at(folded(formula), 0, {"divinityPts": 0}) == 0


def test_a_joined_test_drops_the_side_the_terms_settle() -> None:
    expression = '-1!=c.getCurrentSceneName().indexOf("Tutorial")||m._customBlock_Holes("GambitPts",777,0)<5?0:7'
    formula = level_formula(expression, {'engine.getCurrentSceneName().indexOf("Tutorial")': -1,
                                         'Holes("GambitPts",777,0)': "gambitPoints"})
    assert formula == "ifless(gambitPoints, 5, 0, 7)"


def test_a_rows_text_field_is_named_and_a_test_of_two_numbers_worked_out() -> None:
    field = '(""+h.string(a.engine.getGameAttribute("CustomLists").h.HolesInfo[71][0|t])).split("|")'
    expression = f"1==c.asNumber({field}[1])?c.asNumber({field}[0])*2:c.asNumber({field}[0])"
    named = 'CustomLists.h.HolesInfo[71][3].split("|")[{}]'
    grows = level_formula(expression, {named.format(0): 25, named.format(1): 1}, ("t",), (3,))
    flat = level_formula(expression, {named.format(0): 20, named.format(1): 0}, ("t",), (3,))
    assert (grows, flat) == ("25 * 2", "20")


#: A rule that assigns the scratch map in a sequence, as the scaled blessing's does.
SEQUENCE = GameRule(
    name="Test.Scaled", inputs=("t",), statements=(),
    expression='2==t?(e=a.engine.getGameAttribute("DNSM"),s=Math.max(1,x._customBlock_Eff("All")+c.asNumber(a.engine.getGameAttribute("DNSM").h.Own)),'
               'e.h.Held=s,c.asNumber(a.engine.getGameAttribute("Level")[28+t|0])*Math.min(2,Math.max(.5,10/c.asNumber('
               'a.engine.getGameAttribute("DNSM").h.Held)))):0')


def test_a_run_of_assignments_is_read_back_by_name() -> None:
    terms = {'Eff("All")': "allEfficiency", "DNSM.h.Own": "totalStr", "Level[30]": "L"}
    formula = level_formula(SEQUENCE.expression, terms, SEQUENCE.inputs, (2,))
    for efficiency, own in ((0, 0), (3, 1), (40, 0)):
        game = SEQUENCE.run(2, bindings={"Level": [0] * 30 + [7], "DNSM": {"h": {"Own": own}}, 'Eff("All")': efficiency},
                            with_statements=True)
        drawn = at(folded(formula), 7, {"allEfficiency": efficiency, "totalStr": own})
        assert math.isclose(drawn, game)
