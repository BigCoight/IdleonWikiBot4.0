"""A display formatter the stat formulas reach is no stat: its unread branches are not problems, while
a branch of one that returns a number is."""

from __future__ import annotations

from idleonwikibot.core.bonuses.display_blocks import returns_text, stat_refusals
from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import StatRule

FORMATS = 'function _(){return 1e6<e?Math.round(e/1e6)+".00M#":Math.round(100*e)/100+"#"}'
COUNTS = "function _(){return 1e6<e?Math.round(e/1e6):2*e}"


def test_a_formatter_returns_text_and_a_stat_does_not() -> None:
    assert returns_text(FORMATS)
    assert not returns_text(COUNTS)


def _formulas(code: str) -> Formulas:
    rule = StatRule(inputs=["e"], statements=[], expression=code.removeprefix("function _(){return ").removesuffix("}"))
    return Formulas(rules={"NotateNumber.MultiplierInfo": rule, "SkillStats.Mining": rule},
                    refused={"NotateNumber.TinyE": "guarded by 100>e", "SkillStats.Luck": "guarded by x"})


def test_a_display_blocks_unread_branch_is_left_out_and_a_stats_kept() -> None:
    refused, problems = stat_refusals(_formulas(FORMATS))
    assert refused == {"SkillStats.Luck": "guarded by x"}
    assert problems == []


def test_a_display_block_returning_a_number_is_a_problem() -> None:
    _refused, problems = stat_refusals(_formulas(COUNTS))
    assert [one.split(" ", 2)[1] for one in problems] == ["NotateNumber.MultiplierInfo"]
