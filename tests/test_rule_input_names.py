"""A rule's page input is declared once and read on every build, though the minifier names the rule's
parameters (and a site's locals) afresh in each: the declared term is matched to the one term the rule reads
that differs from it only in those names, one for one. The shop lineup a branch returns is run, not copied."""

from __future__ import annotations

from typing import TypeGuard

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import Fact, read_facts
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.logic.page_inputs import as_read
from idleonwikibot.core.store.event_shop import lineup_of
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.events.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.events.event_shop_rotation import EVENT_SHOP_ROTATION, ROTATION
from idleonwikibot.repos._core.places import Place

#: One branch, as two builds write it: the index parameter is ``t`` in one and ``i`` in the next.
BUILDS = tuple(
    f"""var Q={{}};
Q._customBlock_Calc=function(e,{one},{two}){{if("Cost"==e)return 101==a.engine.getGameAttribute("Upg")[0|{one}]?2:"""
    f"""Math.round(5+3*c.asNumber(a.engine.getGameAttribute("Upg")[0|{one}])+c.asNumber(a.engine.getGameAttribute("Tab")[{two}]));return 0}};
""".encode()
    for one, two in (("t", "i"), ("i", "s"))
)

COST = rules_fact(
    "test_cost_rules", "Calc", ("Cost",), "the test's cost",
    page_inputs={"Cost": {"L": "Upg[t]", "tab": "Tab[i]"}}, place=Place("Rules"),
)


def _facts(*declared: object) -> tuple[Fact[BaseModel], ...]:
    return tuple(one for one in declared if _a_fact(one))


def _a_fact(one: object) -> TypeGuard[Fact[BaseModel]]:
    return isinstance(one, Fact)


def test_a_declared_input_is_read_in_each_build_s_own_names() -> None:
    stored: list[dict[str, str]] = []
    for bundle in BUILDS:
        records, failed = read_facts(parse(bundle), bundle, _facts(COST))
        assert not failed, failed
        stored.append(Rules.model_validate(records[COST.name]).rules["Cost"].page_inputs)
    assert stored == [{"L": "Upg[t]", "tab": "Tab[i]"}, {"L": "Upg[i]", "tab": "Tab[s]"}]


def test_names_are_matched_one_for_one() -> None:
    # ``t`` and ``i`` both standing for ``i`` is no renaming: two inputs are not one.
    assert as_read("Tab[t][i]", {"Tab[i][i]"}, {"i", "s"}) == "Tab[t][i]"
    assert as_read("Tab[t][i]", {"Tab[i][s]"}, {"i", "s"}) == "Tab[i][s]"
    # Only names that may be renamed move; a list's own name does not.
    assert as_read("Tab[t]", {"Upg[t]"}, {"t"}) == "Tab[t]"
    # A term read as declared stays as it is, and two candidates leave it as declared.
    assert as_read("Tab[t]", {"Tab[t]", "Tab[i]"}, {"i"}) == "Tab[t]"
    assert as_read("Tab[t]", {"Tab[i]", "Tab[s]"}, {"i", "s"}) == "Tab[t]"


ROTATED = b"""var Q={};
Q._customBlock_RunCodeOfType=function(e){if("Event_Game_Name"==e)return"The_Ticket";if("EventShop_Rotation"==e)return"3,25,41";return""};
"""


def test_a_rotated_lineup_is_what_its_branch_returns() -> None:
    records, failed = read_facts(parse(ROTATED), ROTATED, _facts(EVENT_SHOP_ROTATION))
    assert not failed, failed
    screen: dict[str, Json] = {"lineup": None, "lineup_from": ROTATION, "chains": []}
    assert lineup_of({EVENT_SCREEN.name: screen, **records}) == [3, 25, 41]
    assert lineup_of({EVENT_SCREEN.name: {"lineup": [10, 7], "chains": []}}) == [10, 7]
    assert lineup_of({EVENT_SCREEN.name: screen}) is None
