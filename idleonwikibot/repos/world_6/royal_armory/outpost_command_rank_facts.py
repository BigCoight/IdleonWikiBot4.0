"""The stationary unit an outpost's Command Rank adds, rank by rank."""

from __future__ import annotations

import re
from collections.abc import Callable
from typing import Any

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_6.royal_armory.command_rank_order import COMMAND_RANK_ORDER
from idleonwikibot.facts.world_6.royal_guardian_rules import ROYAL_GUARDIAN_RULES
from idleonwikibot.models.world_6.royal_armory.outpost_command_rank import (
    OutpostCommandRank,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: Where the rule reads a map's Glorification, by its slot in a map's row.
MAPS, GLORIFIED = "RoyalMaps", 12

#: How far the ranks are run: far enough to see the order repeat many times.
RANKS_RUN = bot_parameter(48, why="a bound, step or probe of the bot's own search, not a value of the game")

#: More unit types than the rule could count; the rule answers 0 past its last.
KINDS_LOOKED_FOR = bot_parameter(16, why="a bound, step or probe of the bot's own search, not a value of the game")

#: The panel's words before the list, and between its last two names. Matched
#: against the game's text as the facts pass stored it, not against code.
LIST_START, LAST_JOIN = "in_the_order_of_", ",_then_"


class OutpostCommandRankFacts(Repository[OutpostCommandRank]):
    """One row per rank over two turns of the order, keyed by the rank.

    ``PassiveUnitsz`` is run for every unit type at each rank, with the rank it
    asks ``RoyalG("OutpostEXPrank", …)`` for bound, and the type whose count
    rose is the one the rank adds. The types are named by the Armory panel's
    text, in the order the rule numbers them; **a panel naming a different
    number of types than the rule counts is refused**, since the names would
    then be paired by guesswork.
    """
    place = Place("Royal Armory")

    def build(self) -> None:
        rules = self.rules(ROYAL_GUARDIAN_RULES)
        order = self.fact(COMMAND_RANK_ORDER)
        if rules is None or order is None:
            return
        units = rules["PassiveUnitsz"].run
        try:
            names = _named(str(order.text))
            kinds = _kinds(units)
            if kinds != len(names):
                raise RuleRefused(f"the rule counts {kinds} unit types, the panel names {len(names)}")
            counts = [_counts(units, rank, 0, kinds) for rank in range(RANKS_RUN + 1)]
            adds = [_risen(counts[rank - 1], counts[rank]) for rank in range(1, RANKS_RUN + 1)]
            glorified = _risen(counts[0], _counts(units, 0, 1, kinds))
        except RuleRefused as error:
            self.refused("its rule", error)
            return
        cycle = _period(adds)
        for rank in range(1, 2 * cycle + 1):
            self.add(str(rank), OutpostCommandRank(
                upgrade=int(order.upgrade), rank=rank, adds=names[adds[rank - 1]], cycle=cycle,
                glorified_adds=names[glorified],
            ))


def _named(text: str) -> list[str]:
    """``…in_the_order_of_Worker,_Trader,_Guard,_then_Surveyor`` as its names.

    Raises:
        RuleRefused: If the text holds no list in that shape.
    """
    if LIST_START not in text or LAST_JOIN not in text:
        raise RuleRefused(f"the panel names no units in order: {text!r}")
    listed = text.split(LIST_START, 1)[1].replace(LAST_JOIN, ",_")
    names = [re.sub(r"[^\w ]", "", one.replace("_", " ")).strip() for one in listed.split(",")]
    if not all(names):
        raise RuleRefused(f"the panel's list holds an empty name: {text!r}")
    return names


def _kinds(run: Callable[..., float]) -> int:
    """How many unit types the rule counts: those an outpost far up the ranks holds any of.

    Raises:
        RuleRefused: If the rule counts more types than are looked for.
    """
    held = _counts(run, RANKS_RUN, 0, KINDS_LOOKED_FOR)
    kinds = next((kind for kind, count in enumerate(held) if count == 0), None)
    if kinds is None:
        raise RuleRefused(f"the rule counts units of {KINDS_LOOKED_FOR} types or more")
    return kinds


def _counts(run: Callable[..., float], rank: int, glorified: int, kinds: int) -> list[int]:
    """How many of each of the first ``kinds`` unit types an outpost at ``rank`` holds."""
    bindings: dict[str, Any] = {
        "RoyalG(...)": lambda name, _map, _which: float(rank),
        MAPS: {0: {GLORIFIED: glorified}},
    }
    return [int(run(0, kind, bindings=bindings)) for kind in range(kinds)]


def _risen(before: list[int], after: list[int]) -> int:
    """The one type whose count rose.

    Raises:
        RuleRefused: If not exactly one did, by one.
    """
    risen = [kind for kind, (was, now) in enumerate(zip(before, after, strict=False)) if now != was]
    if len(risen) != 1 or after[risen[0]] - before[risen[0]] != 1:
        raise RuleRefused(f"a rank changes the units {before} to {after}, not one more of one type")
    return risen[0]


def _period(adds: list[int]) -> int:
    """The shortest length the list repeats at."""
    for length in range(1, len(adds) // 2 + 1):
        if all(adds[at] == adds[at + length] for at in range(len(adds) - length)):
            return length
    return len(adds)
