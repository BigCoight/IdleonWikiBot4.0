"""Killroy's room upgrades, run from the game's own code.

The facts pass reads the end-of-run choice and every read of each upgrade's
slot (``facts.world_2.killroy.killroy_room_rules``). This runs them: the runs an upgrade
needs from the unlock rule, and its numbers from its formula with each other
term at the value ``overrides/tables/killroy_room_upgrades.toml`` states. The
names and pictures come from that file too; **the game names none of the
six**, and a slot the file does not list is a problem, not a row with a made-up
name.

A drop guarded by a condition that draws its own random number is a second
drop riding on the first (a room's extra Skull in its first 150 kills), not
the upgrade's, and is left out. A drop whose item depends on a count -- which
Talent Point tab -- is run over that count and published as the order the
items come in.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping
from typing import Any

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world_2.killroy.killroy_room_rules import (
    KILLROY_ROOM,
    Drop,
    KillroyRoomRecord,
    Unlock,
    Upgrade,
)
from idleonwikibot.models.world_2.killroy.killroy_room_upgrade import (
    KillroyRoomDrop,
    KillroyRoomTerm,
    KillroyRoomUpgrade,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import readable

#: How a formula writes the upgrade's own level.
LEVEL = "L"

#: How the unlock rule writes the upgrade's place in the grid.
POSITION = "n"

#: A level far enough out to tell a formula that stops rising from one that
#: does not.
FAR = bot_parameter(1_000_000, why="a bound, step or probe of the bot's own search, not a value of the game")

#: Where a formula is checked for a constant step per level.
STEPS_CHECKED_AT = bot_parameter((3, 10, 100, 1000), why="a bound, step or probe of the bot's own search, not a value of the game")

#: Decimal places a worked number is kept to: past them is floating-point noise
#: (``0.105`` worked as ``0.10500000000000001``).
PLACES = bot_parameter(12, why="decimal places the bot rounds a fitted value to")

#: How many drops a count-dependent item is run over to find its order.
CYCLE_SEARCHED = bot_parameter(200, why="a bound, step or probe of the bot's own search, not a value of the game")


class KillroyRoomUpgradeFacts(Repository[KillroyRoomUpgrade]):
    """One row per upgrade, keyed by its level's ``OptionsListAccount`` slot."""
    place = Place("Killroy")

    def build(self) -> None:
        fact = self.fact(KILLROY_ROOM)
        if fact is None:
            return
        listed = load("killroy_room_upgrades")
        named = {int(one["slot"]): one for one in listed.get("upgrade", [])}
        terms = [
            KillroyRoomTerm(symbol=one["symbol"], means=one["means"], run_at=one["run_at"])
            for one in listed.get("term", [])
        ]
        symbols = {str(one["term"]): str(one["symbol"]) for one in listed.get("term", [])}
        values = {str(one["term"]): float(one["run_at"]) for one in listed.get("term", [])}
        try:
            offered = readable(fact.offered, symbols)
        except RuleRefused as error:
            self.refused("the offered count", error)
            return
        for position, upgrade in enumerate(fact.upgrades):
            slot = int(upgrade.slot)
            if slot not in named:
                self.version.problem(
                    f"{type(self).__name__}: slot {slot} is a room upgrade "
                    "overrides/tables/killroy_room_upgrades.toml does not name"
                )
                continue
            try:
                row = _upgrade(fact, position, upgrade, named[slot], terms, symbols, values, offered)
            except (RuleRefused, ValueError) as error:
                self.refused(f"slot {slot}", error)
                continue
            self.add(str(slot), row)


def _upgrade(
    fact: KillroyRoomRecord,
    position: int,
    upgrade: Upgrade,
    named: Mapping[str, Any],
    terms: list[KillroyRoomTerm],
    symbols: Mapping[str, str],
    values: Mapping[str, float],
    offered: str) -> KillroyRoomUpgrade:
    """One upgrade's row.

    Raises:
        RuleRefused: If the slot is read in more than one shape, or a formula
            reads a term the override does not state.
    """
    reads = upgrade.reads
    if len(reads) != 1:
        raise RuleRefused(f"read in {len(reads)} shapes, not one")
    read = reads[0]
    slot = int(upgrade.slot)
    own = f"OptionsListAccount[{slot}]"
    expression = str(read.expression)

    def value(level: float) -> float:
        found = run_rule(expression, (), (), {**values, own: level})
        if isinstance(found, bool) or not isinstance(found, int | float):
            raise RuleRefused(f"the formula gives {found!r}, not a number")
        return float(found)

    shown = {**symbols, own: LEVEL}
    in_use = _symbols_in(readable(expression, shown)) | _symbols_in(offered)
    used = [one for one in terms if one.symbol in in_use]
    drops, cycle = _drops(read.drops, values)
    return KillroyRoomUpgrade(
        position=position,
        slot=slot,
        name=named["name"],
        picture=named["picture"],
        runs_to_unlock=_runs(fact.unlock, position),
        kind=read.kind,
        formula=readable(expression, shown),
        terms=used,
        needs_level=bool(read.needs_level),
        at_level_one=round(value(1), PLACES),
        per_level=_step(value),
        cap_level=_cap(value),
        drops=drops,
        item_cycle=cycle,
        offered=offered,
    )


def _symbols_in(formula: str) -> set[str]:
    return set(formula.replace("(", " ").replace(")", " ").replace(",", " ").split())


def _runs(unlock: Unlock, position: int) -> int:
    """The least runs finished at which ``position`` may be chosen."""
    if unlock.always == position:
        return 0
    needed = run_rule(str(unlock.expression), (str(unlock.input_),), (position,), {})
    return math.ceil(real(needed))


def _step(value: Callable[[float], float]) -> float | None:
    """What every level adds, where each adds the same; None otherwise."""
    step = value(2) - value(1)
    for level in STEPS_CHECKED_AT:
        if not math.isclose(value(level), value(1) + (level - 1) * step, rel_tol=1e-9, abs_tol=1e-12):
            return None
    return round(step, PLACES)


def _cap(value: Callable[[float], float]) -> int | None:
    """The level from which the formula stops rising, or None."""
    far = value(FAR)
    if not math.isclose(far, value(FAR + 1)) or math.isclose(far, value(1)):
        return None
    return least_whole(lambda level: value(level) >= far - 1e-12, 1, FAR)


def _drops(found: list[Drop], values: Mapping[str, float]) -> tuple[list[KillroyRoomDrop], list[str]]:
    """The upgrade's own drops, and the order of a count-dependent item.

    Raises:
        RuleRefused: If a count-dependent drop reads a term the override does
            not state.
    """
    plain = [
        KillroyRoomDrop(item=str(one.item), share=round(float(one.share), PLACES))
        for one in found
        if one.when is None and one.item is not None
    ]
    guarded = [one for one in found if one.when is not None]
    counted = [one for one in guarded if "randomFloat" not in str(one.when)]
    if not counted:
        return plain, []
    counter = _counter(counted, values)
    items: list[str] = []
    for count in range(CYCLE_SEARCHED):
        bindings = {**values, counter: float(count)}
        for one in counted:
            if run_rule(str(one.when), (), (), bindings):
                items.append(str(one.item) if one.item else str(run_rule(str(one.item_rule), (), (), bindings)))
                break
        else:
            raise RuleRefused(f"no drop is taken at {counter} = {count}")
    return plain, items[: _period(items)]


def _counter(counted: list[Drop], values: Mapping[str, float]) -> str:
    """The one stated term every count-dependent condition reads."""
    read = {term for term in values for one in counted if term in _term_names(str(one.when))}
    if len(read) != 1:
        raise RuleRefused(f"the drops' conditions read {sorted(read)}, not one count")
    return read.pop()


def _term_names(expression: str) -> set[str]:
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.core.logic.term_names import term_name

    tree = parse(f"({expression});".encode())
    names: set[str] = set()
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        named = term_name(node)
        if named is not None:
            names.add(named)
        stack.extend(node.children)
    return names


def _period(items: list[str]) -> int:
    """The shortest length the list repeats at."""
    for length in range(1, len(items) // 2 + 1):
        if all(items[at] == items[at + length] for at in range(len(items) - length)):
            return length
    return len(items)
