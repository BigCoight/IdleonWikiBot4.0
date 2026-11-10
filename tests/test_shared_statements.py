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


SCALED = (
    'x._customBlock_Totals=function(e){'
    'a.engine.getGameAttribute("DNSM").h.DN=0;'
    'if(-1==m._customBlock_Dungon()&&("STR"==e?(t=a.engine.getGameAttribute("DNSM"),'
    'i=c.asNumber(a.engine.getGameAttribute("DNSM").h.DN)*(1+m._customBlock_Shrine(1)/100),t.h.DN=i):'
    '"AGI"==e?(t=a.engine.getGameAttribute("DNSM"),'
    'i=c.asNumber(a.engine.getGameAttribute("DNSM").h.DN)*(1+m._customBlock_Shrine(2)/100),t.h.DN=i):'
    '"LUK"==e&&(t=a.engine.getGameAttribute("DNSM"),'
    'i=c.asNumber(a.engine.getGameAttribute("DNSM").h.DN)*(1+m._customBlock_Shrine(4)/100),t.h.DN=i)),'
    '-1==m._customBlock_Dungon()){a.engine.getGameAttribute("DNSM").h.DN2='
    'c.asNumber(a.engine.getGameAttribute("DNSM").h.DN2)+m._customBlock_Shrine(5)}'
    'return"STR"==e?c.asNumber(a.engine.getGameAttribute("DNSM").h.DN)+c.asNumber(a.engine.getGameAttribute("DNSM").h.DN2):'
    '"AGI"==e?c.asNumber(a.engine.getGameAttribute("DNSM").h.DN):'
    '"WIS"==e?c.asNumber(a.engine.getGameAttribute("DNSM").h.DN):0};'
)


def _scaled(key: str) -> str:
    source = SCALED.encode("utf-8")
    body = function_bodies(parse(source).root_node, source)["Totals"]
    rules, refused = block_rules(body, source, "Totals")
    assert not refused
    return " ".join(str(one) for one in entries(table(rules[key]), "statements"))


def test_a_keyed_choice_before_the_branches_gives_each_key_its_own_arm() -> None:
    strength, agility, wisdom = _scaled("STR"), _scaled("AGI"), _scaled("WIS")
    assert "Shrine(1)" in strength and "Shrine(2)" not in strength and "Shrine(4)" not in strength
    assert "Shrine(2)" in agility and "Shrine(1)" not in agility
    # The right side of `"LUK" == e && (...)` runs for LUK only.
    assert not any(f"Shrine({one})" in wisdom for one in (1, 2, 4))


def test_a_guard_the_key_does_not_settle_is_looked_through() -> None:
    assert "Shrine(5)" in _scaled("STR")


def test_a_fresh_value_set_under_a_guard_the_key_does_not_settle_is_left_out() -> None:
    code = (
        b'x._customBlock_Made=function(e){var t=a.engine.getGameAttribute("DNSM");'
        b'if(!Object.prototype.hasOwnProperty.call(t.h,"Held")){t=a.engine.getGameAttribute("DNSM");'
        b'var i=new l;t.h.Held=i}'
        b'return"A"==e?m._customBlock_Shrine(1)+c.asNumber(a.engine.getGameAttribute("DNSM").h.Held.h.a):0};'
    )
    body = function_bodies(parse(code).root_node, code)["Made"]
    rules, _ = block_rules(body, code, "Made")
    assert not entries(table(rules["A"]), "statements")
