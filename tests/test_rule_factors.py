"""``factor_reading`` picks the one factor of a product that reads a term."""

import pytest

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.repos._core.rule_factors import factor_reading

RULE = '(1+99*c.asNumber(a.engine.getGameAttribute("Opt")[4]))*Math.max(1,c.asNumber(a.engine.getGameAttribute("Gaming")[8]))*(1+m._customBlock_X("k",1,0)/100)'


def test_the_factor_that_reads_the_term_is_returned_whole() -> None:
    assert factor_reading(RULE, "Gaming[8]") == 'Math.max(1,c.asNumber(a.engine.getGameAttribute("Gaming")[8]))'
    assert factor_reading(RULE, "Opt[4]").startswith("1+99*")


def test_a_term_no_factor_reads_is_refused() -> None:
    with pytest.raises(RuleRefused):
        factor_reading(RULE, "Gaming[9]")
