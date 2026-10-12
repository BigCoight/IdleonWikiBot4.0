"""How a term of a stat's formula stacks, read from its place in the formula's tree."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.bonuses.stacking import term_stacking
from idleonwikibot.repos.base import Loader
from idleonwikibot.repos.misc.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.version import Version

A = 'm._customBlock_Bonus("A",0,0)'
B = 'm._customBlock_Bonus("B",0,0)'
C = 'm._customBlock_Bonus("C",0,0)'


def _kinds(code: str) -> dict[str, set[tuple[str, bool]]]:
    found = term_stacking("function _(){" + code + "}")
    return {str(term).split("'")[1]: {(one.kind, one.divides) for one in ways} for term, ways in found.items()}


def test_a_term_of_the_sum_is_added_and_its_coefficient_is_looked_through() -> None:
    assert _kinds(f"return 5+30*{A}+{B}")["A"] == {("added", False)}


def test_a_percent_factor_alone_and_in_a_group() -> None:
    found = _kinds(f"return 10*(1+{A}/100)*(1+({B}+{C})/100)")
    assert found["A"] == {("percent", False)}
    assert found["B"] == found["C"] == {("percent group", False)}


def test_a_factor_under_a_division_divides() -> None:
    found = _kinds(f"return 5e3/((1+{A}/100)*Math.max(1,{B}))")
    assert found["A"] == {("percent", True)}
    assert found["B"] == {("floor", False)}


def test_caps_gates_and_rounding() -> None:
    found = _kinds(f"return 1=={A}?Math.min(4,Math.floor({B})):{C}*2")
    assert found["A"] == {("gate", False)}
    assert found["B"] == {("cap", False)}
    assert found["C"] == {("added", False)}


def test_a_term_is_followed_through_a_table_field_whatever_alias_reads_it() -> None:
    code = (f'var t=a.engine.getGameAttribute("DNSM");s={A}+{B};t.h.Total=s;'
            f'return 2*(1+c.asNumber(a.engine.getGameAttribute("DNSM").h.Total)/100)')
    found = _kinds(code)
    assert found["A"] == found["B"] == {("percent group", False)}


def test_build_122_monument_and_gaming_terms(extracted: Callable[[str], Version]) -> None:
    stats = Loader(extracted("1.22")).get(StatBonusRepo).by_key
    speed = {one.name: one for one in stats["GamingStatType.SproutGrowthTime"].grants}
    assert speed["Chartreuse"].stacks == ["percent"] and speed["Chartreuse"].divides
    vibes = {one.name: one for one in stats["Holes.MonumentROGbonuses"].grants}["Monumental Vibes"]
    assert "multiplier group" in vibes.stacks and vibes.group


def test_a_factor_kept_and_summed_again_joins_that_group() -> None:
    code = (f'var e=a.engine.getGameAttribute("DNSM");s=1+{A}/100;e.h.Held=s;'
            f's=c.asNumber(a.engine.getGameAttribute("DNSM").h.Held)+{B}/100;e.h.Held=s;'
            f'return 10*c.asNumber(a.engine.getGameAttribute("DNSM").h.Held)')
    assert _kinds(code)["A"] == {("percent group", False)}


def test_build_122_monument_cards_say_how_each_reward_stacks(extracted: Callable[[str], Version]) -> None:
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.subjects.caverns.monuments import monument_rows

    bravery = monument_rows(Source.for_version(extracted("1.22")))[0]["rewards"]
    assert bravery[9]["stacks"].startswith("Additive")
    assert bravery[5]["stacks"] == "Multiplicative"
    assert bravery[0]["stacks"] == "Additive (Mining Efficiency)"
