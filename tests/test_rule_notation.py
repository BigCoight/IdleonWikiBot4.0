"""A rule written as formula text: its page inputs by name, its server values at the build's."""

from __future__ import annotations

import pytest

from idleonwikibot.core.logic.rule_environment import Build, Environment
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.cost_formula import at
from idleonwikibot.core.wiki.rule_notation import named_formula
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


def test_a_server_value_the_build_lacks_refuses() -> None:
    with pytest.raises(RuleRefused, match="server.Multi"):
        named_formula(RULE, [1], _built({}))
