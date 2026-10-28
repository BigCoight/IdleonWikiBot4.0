"""The Menagerie's stored rules, run the way the repositories need them."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos._core.rule_text import level_formula

#: The rules' inputs: ``t`` the list (0 missions, 1 unlocks, 2 boosts), ``i`` the row.
INPUTS = ("t", "i")
MISSIONS = pending(0)
UNLOCKS = pending(1)
BOOSTS = pending(2)
#: The save field holding the Menagerie Rank, as the rules name it.
RANK = "Menagerie[0][2]"
#: The ranks searched for where a row opens or the Shells a rank stop changing.
RANKS_SEARCHED = bot_parameter(1000, why="a bound, step or probe of the bot's own search, not a value of the game")


def expression(rules: Rules, key: str) -> str:
    """The code ``MenagerieStuff`` returns for ``key``."""
    return str(rules.model_dump()["rules"][key]["expression"])


def run(rules: Rules, key: str, t: int, i: int = 0, rank: int | None = None,
        bindings: dict[str, Any] | None = None) -> Any:
    """``MenagerieStuff(key, t, i)``, at ``rank`` where the rule reads it, with any other terms ``bindings``."""
    bound = dict(bindings or {})
    if rank is not None:
        bound[RANK] = rank
    return run_rule(expression(rules, key), INPUTS, (t, i), bound)


def rank_formula(rules: Rules, key: str, t: int) -> str:
    """``MenagerieStuff(key, t)`` as a formula of the rank ``L``, in the calculator's language."""
    return level_formula(expression(rules, key), {RANK: "L"}, INPUTS, (t, 0))


def open_at(rules: Rules, kind: int, position: int) -> int | None:
    """The first rank at which the ``kind`` row at ``position`` is open; None if none is."""
    return next((rank for rank in range(RANKS_SEARCHED) if run(rules, "UpgUnlocked", kind, rank=rank) > position), None)
