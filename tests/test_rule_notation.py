"""A rule written as formula text: its page inputs by name, its server values at the build's."""

from __future__ import annotations

import pytest

from idleonwikibot.core.logic.rule_environment import Build, Environment
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.cost_formula import at, folded
from idleonwikibot.core.wiki.fact_missing import FactMissing
from idleonwikibot.core.wiki.rule_notation import TermSource, worded, worded_inputs
from idleonwikibot.core.wiki.rule_pricing import named_formula
from idleonwikibot.facts._core.rules import GameRule, RuleReads

RULE = GameRule(
    name="Test.Multi", inputs=("t",), statements=(),
    expression='Math.max(1, (1 + m._customBlock_CardBonusREAL(65) / 100) * u.getServerVarLoad("Multi") * a.engine.getGameAttribute("NONdummies")[42])',
    reads=RuleReads(engine=["server.Multi"]),
    page_inputs={"CardBonus65": "CardBonusREAL(65)", "NONdummies42": "NONdummies[42]"},
)


def _built(server: dict[str, float]) -> Environment:
    def section(name: str) -> None:
        raise KeyError(name)

    return Environment(Build(section=section, server=server))


def test_inputs_are_named_and_the_server_value_is_written_in() -> None:
    formula = named_formula(RULE, [1], _built({"Multi": 2.5}))
    assert formula == "max(1, (1 + CardBonus65 / 100) * 2.5 * NONdummies42)"
    assert at(formula, 0, {"CardBonus65": 20, "NONdummies42": 3}) == pytest.approx(9)


def test_a_level_input_is_checked_as_the_level() -> None:
    rule = GameRule(
        name="Test.Rack", inputs=(), statements=(),
        expression='1 + (a.engine.getGameAttribute("Spelunk")[46].length + m._customBlock_Companions(31)) / 100',
        page_inputs={"L": "Spelunk[46].length", "pet": "Companions(31)"},
    )
    formula = named_formula(rule, [], _built({}))
    assert formula == "1 + (L + pet) / 100"
    assert at(formula, 5, {"pet": 15}) == pytest.approx(1.2)


def test_a_choice_its_test_decides_folds_to_the_branch_it_takes() -> None:
    assert folded("ifless(0, 1, 1 + L / 100, 0.25 * (1 + L / 100))") == "1 + L / 100"
    assert folded("ifless(0, 0, 1 + L / 100, 0.25 * (1 + L / 100))") == "0.25 * (1 + L / 100)"
    assert folded("ifequal(2, 2, L, 0)") == "L"
    assert folded("ifless(L, 1, 2, 3)") == "ifless(L, 1, 2, 3)"


def test_a_bound_input_is_its_number_and_the_choice_it_decides_is_taken() -> None:
    rule = GameRule(
        name="Test.Vine", inputs=(), statements=(),
        expression='0 < m._customBlock_Stuff2("Gold",0,0) ? 1 + a.engine.getGameAttribute("Spelunk")[54].length / 100'
                   ' : 0.25 * (1 + a.engine.getGameAttribute("Spelunk")[54].length / 100)',
        page_inputs={"L": "Spelunk[54].length", "gold": 'Stuff2("Gold",0,0)'},
    )
    assert named_formula(rule, [], _built({}), {"gold": 1}) == "1 + L / 100"
    assert named_formula(rule, [], _built({}), {"gold": 0}) == "0.25 * (1 + L / 100)"
    with pytest.raises(RuleRefused, match="no page input silver"):
        named_formula(rule, [], _built({}), {"silver": 1})


def test_a_server_value_the_build_lacks_refuses() -> None:
    with pytest.raises(RuleRefused, match="server.Multi"):
        named_formula(RULE, [1], _built({}))


def test_each_input_is_its_sources_words_linked() -> None:
    sources = {
        "CardBonusREAL(65)": [TermSource("Frog Card", "Cards", "Cards"), TermSource("Glaciaxus Card", "Cards", "Cards")],
        'Summoning("VotingBonusz",14,0)': [TermSource("Bonus Ballot", "Bonus Ballot", "Bonus Ballot")],
        'RandomEvent("FractalIslandBonus",1,999)': [TermSource("Fractal Island", "Island Expeditions", "Island Expeditions")],
    }
    words = worded_inputs({"Card": "CardBonusREAL(65)", "Vote": "Summoning('VotingBonusz', 14, 0)",
                           "Fractal": "RandomEvent('FractalIslandBonus', 1, 999)"}, sources)
    assert words == {"Card": "[[Cards]] (Frog Card and Glaciaxus Card)", "Vote": "[[Bonus Ballot]]",
                     "Fractal": "[[Island Expeditions|Fractal Island]]"}
    assert worded("max(1, Card / 100 * Vote2 * Vote)", words) == "max(1, [[Cards]] (Frog Card and Glaciaxus Card) / 100 * Vote2 * [[Bonus Ballot]])"


def test_an_input_with_no_source_refuses_naming_it() -> None:
    with pytest.raises(FactMissing, match="NONdummies42"):
        worded_inputs(dict(RULE.page_inputs), {"CardBonusREAL(65)": [TermSource("Frog Card", "Cards")]})
