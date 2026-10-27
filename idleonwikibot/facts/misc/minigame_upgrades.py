"""The Hoops and Darts minigames' upgrades, read from the screen that draws them.

Each minigame's upgrade screen draws the selected upgrade's text from a literal
array, the prompt first::

    ["Select_an_upgrade,...", "+{%_Damage_to_Monsters", ...][selected + 1]

and fills ``{`` with the upgrade's level, ``OptionsListAccount[419 + selected]``
for Hoops. The minigame is told apart by the cost rule the same statement asks,
``Thingies("HoopsUpgCost")`` or ``Thingies("DartsUpgCost")``.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    holds_token,
    literal,
    matches,
    text_of,
)
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The cost rule's key for each minigame, which names it.
MINIGAMES = {"Hoops": "HoopsUpgCost", "Darts": "DartsUpgCost"}

#: What the arrays open with.
PROMPT = "Select_an_upgrade"

#: Where an upgrade's level is kept.
ACCOUNT = '"OptionsListAccount")'


def read_minigame_upgrades(root: Node, source: bytes) -> Record:
    """``{"minigames": [{"minigame", "level_slot", "upgrades": [text, ...]}]}``.

    Raises:
        FactNotFound: If a minigame's array, or its level slot, is not found once.
    """
    arrays = [
        one["array"]
        for one in matches(root, "((array . (string (string_fragment) @first)) @array)")
        if text_of(one["first"], source).startswith(PROMPT)
    ]
    found = []
    for minigame, key in MINIGAMES.items():
        mine = [one for one in arrays if key in text_of(_statement(one), source)]
        if len(mine) != 1:
            raise FactNotFound(f"{minigame}: {len(mine)} upgrade arrays, not one")
        texts = [literal(one, source) for one in mine[0].named_children]
        found.append({
            "minigame": minigame,
            "level_slot": _level_slot(_statement(mine[0]), source, minigame),
            "upgrades": texts[1:],
        })
    return {"minigames": found}


def _statement(node: Node) -> Node:
    """The statement a node is part of."""
    while node.parent is not None and not node.type.endswith("statement"):
        node = node.parent
    return node


def _level_slot(statement: Node, source: bytes, minigame: str) -> int:
    """The ``n`` of ``OptionsListAccount[Math.round(n + selected)]``."""
    slots = {
        int(parse_number(text_of(one["base"], source)))
        for one in matches(
            statement,
            "((subscript_expression object: (_) @owner index: (call_expression arguments:"
            " (arguments (binary_expression left: (number) @base)))))",
        )
        if holds_token(one["owner"], source, "OptionsListAccount") and text_of(one["owner"], source).endswith(ACCOUNT)
    }
    if len(slots) != 1:
        raise FactNotFound(f"{minigame}: the level is read at {sorted(slots)}, not one slot")
    return slots.pop()


class Minigame(Model):
    """One of ``MinigameUpgradesRecord.minigames``."""

    minigame: str
    level_slot: int
    upgrades: list[str]


class MinigameUpgradesRecord(Model):
    """The ``minigame_upgrades`` record."""

    minigames: list[Minigame]


MINIGAME_UPGRADES = Fact(
    name="minigame_upgrades",
    at=WHOLE_FILE,
    about="the Hoops and Darts upgrades and where their levels are kept",
    read=read_minigame_upgrades,
    gives=MinigameUpgradesRecord,
)
