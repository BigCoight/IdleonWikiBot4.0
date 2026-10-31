"""The game's lists a rule's code reads by name."""

from __future__ import annotations

from idleonwikibot.core.bonuses.code_lists import code_lists


def test_a_list_read_by_name_is_found_and_a_save_read_is_not() -> None:
    code = ('a.engine.getGameAttribute("CustomLists").h.HolesInfo[12][t]'
            '+b.engine.getGameAttribute("CustomMaps").h.TalentIconNames[i]+a.engine.getGameAttribute("Holes")[1][0]')
    assert code_lists(code) == {"HolesInfo", "TalentIconNames"}
    assert code_lists("1+2") == frozenset()
