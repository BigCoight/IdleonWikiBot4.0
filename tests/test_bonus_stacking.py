"""How a term of a stat's formula stacks, read from its place in the formula's tree."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.bonuses.stacking import field_stacking, term_stacking
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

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


def test_monument_and_gaming_terms(cut: Callable[..., Version]) -> None:
    stats = Loader(cut()).get(StatBonusRepo).by_key
    speed = {one.name: one for one in stats["GamingStatType.SproutGrowthTime"].grants}
    assert speed["Chartreuse"].stacks == ["percent"] and speed["Chartreuse"].divides
    vibes = {one.name: one for one in stats["Holes.MonumentROGbonuses"].grants}["Monumental Vibes"]
    assert "multiplier group" in vibes.stacks and vibes.group


def test_a_factor_kept_and_summed_again_joins_that_group() -> None:
    code = (f'var e=a.engine.getGameAttribute("DNSM");s=1+{A}/100;e.h.Held=s;'
            f's=c.asNumber(a.engine.getGameAttribute("DNSM").h.Held)+{B}/100;e.h.Held=s;'
            f'return 10*c.asNumber(a.engine.getGameAttribute("DNSM").h.Held)')
    assert _kinds(code)["A"] == {("percent group", False)}


def test_monument_cards_say_how_each_reward_stacks(cut: Callable[..., Version]) -> None:
    from idleonwikibot.repos.world_5.the_caverns.monuments.made_monument_repo import (
        MadeMonumentRepo,
    )
    from idleonwikibot.views.plumbing.bonus_index.bonus_display import stacking_words

    bravery = [stacking_words(one) for one in Loader(cut()).get(MadeMonumentRepo).as_list[0].rewards]
    assert bravery[9].startswith("Additive")
    assert bravery[5] == "Multiplicative"
    assert bravery[0] == "Additive (Mining Efficiency)"


DNSM = 'a.engine.getGameAttribute("DNSM")'


def _named(code: str) -> dict[str, set[str]]:
    found = term_stacking("function _(){" + code + "}")
    return {str(term): {one.kind for one in ways} for term, ways in found.items()}


def test_a_map_read_is_looked_through_its_h_step() -> None:
    # DNSM.h.AlchBubbles.h.W6 is one bubble's value; stopping at the `.h` left
    # 420 bonuses in 122 stats with no place in their formula.
    found = _named(f"return 10*(1+(c.asNumber({DNSM}.h.AlchBubbles.h.W6)+{A})/100)")
    assert found["DNSM.AlchBubbles['W6']"] == found["Bonus('A', 0, 0)"] == {"percent group"}


def test_the_last_value_of_a_comma_sequence_is_the_value() -> None:
    # Critical Damage returns `e.h.CritDmgSTR=t, ..., 1.2+(...)/100`.
    found = _named(f'var e={DNSM};return e.h.Held=2,1.2+({A}+{B})/100')
    assert found["Bonus('A', 0, 0)"] == found["Bonus('B', 0, 0)"] == {"added"}


def test_a_map_entry_written_through_a_local_holding_the_field_is_followed() -> None:
    # The total stats are cached in DNSM.h.TotStatMAP under a computed key and
    # the rule returns that entry: the sum's terms are the stat's.
    code = (f"return (t={DNSM}.h.TotStatMAP,i=Math.floor({A}+{B}*(1+{C}/100)),"
            f"t.h[e]=i,{DNSM}.h.TotStatMAP.h[e])")
    found = _named(code)
    assert found["Bonus('A', 0, 0)"] == {"added"}
    assert found["Bonus('C', 0, 0)"] == {"percent"}


def test_a_value_only_stored_where_the_rule_never_reads_it_is_not_the_stats() -> None:
    # Talent Points also writes each talent's max level and never reads it:
    # those bonuses add no points, and a '?' or 'added' would say they do.
    found = _named(f'var t=a.engine.getGameAttribute("SkillLevelsMAX");t[10]=100+{A};return {B}')
    assert found["Bonus('A', 0, 0)"] == {"stored"}
    assert found["Bonus('B', 0, 0)"] == {"added"}


def test_a_max_or_min_written_to_the_same_entry_is_a_store() -> None:
    # `SkillLevelsMAX[87] = Math.max(100 + Math.min(talent, level), SkillLevelsMAX[87])`:
    # the entry is read only by its own write, so the talent is no point of the sum.
    entry = 'a.engine.getGameAttribute("SkillLevelsMAX")[87]'
    code = (f"{entry}=Math.max(100+Math.min({A},3),{entry});return {B}")
    found = _named(code)
    assert found["Bonus('A', 0, 0)"] == {"stored"}
    assert found["Bonus('B', 0, 0)"] == {"added"}


def test_a_test_that_only_decides_a_store_is_part_of_the_store() -> None:
    entry = 'a.engine.getGameAttribute("SkillLevelsMAX")[658]'
    code = f"0<{A}&&({entry}={A});return {B}"
    assert _named(code)["Bonus('A', 0, 0)"] == {"stored"}


def test_a_rule_that_sets_values_and_returns_a_constant_stores_nothing() -> None:
    # A setter's writes are its purpose: the gate stays a gate.
    entry = 'a.engine.getGameAttribute("Shrine")[4]'
    code = f"0=={A}&&({entry}=0);return 1"
    assert _named(code)["Bonus('A', 0, 0)"] == {"gate"}


def test_an_entry_written_by_a_computed_key_is_read_by_any_entry_read() -> None:
    # Talent Points adds a bubble into `TalentDLbonus[i]` for the tab `i` and
    # later reads `TalentDLbonus[4]`: the bubble is part of the points.
    code = (f"{DNSM}.h.L=[1,2,3,4,5];for(i=0;i<4;i++){DNSM}.h.L[i]={DNSM}.h.L[i]+{A};"
            f"return {DNSM}.h.L[4]+{B}")
    assert _named(code)["Bonus('A', 0, 0)"] == {"added"}


def test_a_value_pushed_onto_a_returned_list_is_the_stats() -> None:
    # Talent Points pushes one entry per tab, tab 4 in one branch of a test or
    # the other, and returns the list: every pushed term is part of the value.
    code = (f"return {DNSM}.h.L=[],{DNSM}.h.L.push(5+{A}),"
            f"1==x?{DNSM}.h.L.push({B}):{DNSM}.h.L.push(2+{C}),{DNSM}.h.L")
    found = _named(code)
    assert found["Bonus('A', 0, 0)"] == found["Bonus('C', 0, 0)"] == {"added"}


def test_values_pushed_and_multiplied_back_are_numbered_by_push() -> None:
    # Max MP pushes a base and a percent factor and returns L[0]*L[1].
    code = (f"return {DNSM}.h.L=[],{DNSM}.h.L.push(10+{A}),{DNSM}.h.L.push(1+{B}/100),"
            f"c.asNumber({DNSM}.h.L[0])*c.asNumber({DNSM}.h.L[1])")
    found = _named(code)
    # A is summed with the base 10, and the sum is the factor.
    assert found["Bonus('A', 0, 0)"] == {"multiplier group"}
    assert found["Bonus('B', 0, 0)"] == {"percent"}


def test_a_term_added_to_a_constant_base_is_a_group_with_it() -> None:
    # A Gold Ball reward is (3 + the Slime's) times the extra percent: the Slime is no factor of its own.
    found = _named(f"return Math.round((3+{A})*(1+{B}/100))")
    assert found["Bonus('A', 0, 0)"] == {"multiplier group"}
    assert found["Bonus('B', 0, 0)"] == {"percent"}


def test_a_term_that_picks_an_entry_is_a_gate() -> None:
    # Egg Capacity reads Breeding[0][3 + capacity - 1]: the term picks a slot.
    found = _named(f'return a.engine.getGameAttribute("Breeding")[0][3+{A}-1]')
    assert found["Bonus('A', 0, 0)"] == {"gate"}


def test_a_total_scaled_and_written_back_keeps_its_carriers_added() -> None:
    # TotalStats scales the worn total (`i = DN * (1 + x / 100); t.h.DN = i`)
    # before the stat adds it: the rows summed into the total are still added,
    # and the scaling is a percent of its own.
    code = (f"function _(){{t={DNSM};i=c.asNumber({DNSM}.h.DN)*(1+{B}/100);t.h.DN=i;"
            f"t={DNSM};i=c.asNumber({DNSM}.h.DN);i+={A};t.h.DN=i;"
            f"t={DNSM};i=c.asNumber({DNSM}.h.DN)+c.asNumber({DNSM}.h.DN2);t.h.DN=i;"
            f"return 2*(1+{C}/100)*c.asNumber({DNSM}.h.DN)}}")
    assert {one.kind for one in field_stacking(code, "DN")} == {"multiplier"}
    assert _named(code[len("function _(){"):-1])["Bonus('B', 0, 0)"] == {"percent"}


def test_a_local_set_on_every_arm_after_an_earlier_binding_holds_the_arms_field() -> None:
    code = (f"t={DNSM};t.h.X=1;"
            f"return (1==q?(t={DNSM}.h.TotStatMAP,i={A}):(t={DNSM}.h.TotStatMAP,i={B}),"
            f"t.h[e]=i,{DNSM}.h.TotStatMAP.h[e])")
    found = _named(code)
    assert found["Bonus('A', 0, 0)"] == found["Bonus('B', 0, 0)"] == {"added"}
