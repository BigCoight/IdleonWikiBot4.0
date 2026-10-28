"""A stat branch carries the totals its function computes before its branches."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import (
    block_rules,
    function_bodies,
)
from idleonwikibot.facts.shapes.values import entries, table

CODE = (
    'x._customBlock_Rates=function(e){'
    'a.engine.getGameAttribute("DNSM").h.ALL=0;'
    'if("Fighting"!=e){var t=a.engine.getGameAttribute("DNSM"),'
    'i=c.asNumber(a.engine.getGameAttribute("DNSM").h.ALL)+m._customBlock_Shrine(8);t.h.ALL=i}'
    'a.engine.getGameAttribute("DNSM").h.UNUSED=m._customBlock_Shrine(3);'
    'return"Mining"==e?2+c.asNumber(a.engine.getGameAttribute("DNSM").h.ALL):'
    '"Fighting"==e?3+c.asNumber(a.engine.getGameAttribute("DNSM").h.ALL):0};'
)


def _rules() -> dict[str, Json]:
    source = CODE.encode("utf-8")
    body = function_bodies(parse(source).root_node, source)["Rates"]
    rules, refused = block_rules(body, source, "Rates")
    assert not refused
    return rules


def test_a_branch_carries_the_shared_total_it_reads() -> None:
    mining = _rules()["Mining"]
    said = " ".join(str(one) for one in entries(table(mining), "statements"))
    # The total and the local it is computed in, guarded by "Fighting" != e.
    assert "Shrine(8)" in said and "t.h.ALL=i" in said
    # A value the branch does not read is left out.
    assert "Shrine(3)" not in said


def test_a_guard_the_key_fails_keeps_its_statement_out() -> None:
    fighting = _rules()["Fighting"]
    said = " ".join(str(one) for one in entries(table(fighting), "statements"))
    assert "Shrine(8)" not in said
    assert ".h.ALL=0" in said
