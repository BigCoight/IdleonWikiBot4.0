"""The game's lists a rule's code reads by name."""

from __future__ import annotations

from idleonwikibot.core.bonuses.code_lists import code_indexes, code_lists


def test_a_list_read_by_name_is_found_and_a_save_read_is_not() -> None:
    code = ('a.engine.getGameAttribute("CustomLists").h.HolesInfo[12][t]'
            '+b.engine.getGameAttribute("CustomMaps").h.TalentIconNames[i]+a.engine.getGameAttribute("Holes")[1][0]')
    assert code_lists(code) == {"HolesInfo", "TalentIconNames"}
    assert code_lists("1+2") == frozenset()


def test_a_list_is_keyed_by_the_inputs_indexing_it_a_number_index_passed_over() -> None:
    held = 'a.engine.getGameAttribute("CustomLists").h'
    code = f"function _(){{return {held}.CosmoUpgrades[0|t][0|i][0]*{held}.Research[58][0|t]+{held}.Plain[3]}}"
    assert code_indexes(code, ["t", "i"]) == {"CosmoUpgrades": (0, 1), "Research": (0,)}


def test_an_input_the_code_sets_or_reads_through_a_lookup_indexes_nothing() -> None:
    held = 'a.engine.getGameAttribute("CustomLists").h'
    code = (f"function _(){{for(s=0;80>s;)i=s++,x+={held}.Exotic[i][3];"
            f"return {held}.Gods[0|a.engine.getGameAttribute(\"Divinity\")[t+12]][13]+{held}.Plain[t]}}")
    assert code_indexes(code, ["t", "i"]) == {"Plain": (0,)}
