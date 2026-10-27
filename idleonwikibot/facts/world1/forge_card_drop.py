"""What taking bars out of the forge rolls for a card, which the game keeps in code.

The roll is made in the inventory's handler (``scripts.ActorEvents_38``), when
finished bars move from a forge slot into the inventory::

    1 == barsMoving && 3 < moved
        && Math.ceil(ForgeEtcDetails("CardChanceBONUS", 0)) * Math.pow(Math.max(0, moved), .6)
           > c.randomInt(1, 0 | ForgeEtcDetails("CardChance", slot))
    ... card = 4 > slot ? "CardsC16" : "CardsD16"

``slot`` is ``Math.floor((ItemDragID - 2) / 3)``, the forge slot the bars left.
The roll's size is a threshold chain in ``_customBlock_ForgeEtcDetails``
(``4>t?100:8>t?400:12>t||16>t?1e5:400``); the bonus is ``1 + ForgeStats(5) / 100``;
and ``ForgeStats(5)`` is ``2 * FurnaceLevels[5]``, the Puff Puff Go upgrade. The
forge screen (``scripts.ActorEvents_29``) shows slots ``t + 4 * MenuType2TabSelected``
on a tab, and caps each upgrade at ``RANDOlist[42][upgrade]``.

**A collection rolls once and drops one card**, and only when more than
``more_than_bars`` bars move at once. **The bonus is rounded up before it
multiplies**, so it is a whole multiplier, never the percentage the screen
prints. The chain's last value sits past the last slot and is never reached;
it is kept so a build that adds slots is read rather than guessed.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    branch_value,
    function_body,
    holds_token,
    literal,
    matches,
    text_of,
    threshold_chain,
    unwrapped,
    written,
)
from idleonwikibot.core.extract.code_shapes import field, operator_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record, walk
from idleonwikibot.models._core.base import Model

#: The inventory's behaviour, which takes bars out of the forge and rolls.
INVENTORY = "scripts.ActorEvents_38"

#: The behaviour drawing the forge screen: its tabs and its upgrades' caps.
FORGE_SCREEN = "scripts.ActorEvents_29"

#: The dispatch function answering the roll's size and its bonus.
DETAILS = "ForgeEtcDetails"

#: The dispatch function answering the forge upgrades' totals.
STATS = "ForgeStats"


def read_forge_card_drop(root: Node, source: bytes) -> Record:
    """The rule above, as named fields.

    Raises:
        FactNotFound: If any part is missing or not the shape above.
    """
    details = function_body(root, source, DETAILS)
    rolls = threshold_chain(branch_value(details, source, "CardChance"), source)
    stat, divisor = _bonus(branch_value(details, source, "CardChanceBONUS"), source)
    per_level, upgrade = _stat(function_body(root, source, STATS), source, stat)
    inventory = behaviour_prototype(root, source, INVENTORY)
    roll = _roll(inventory, source)
    cards = _cards(inventory, source, roll["slot"])
    screen = behaviour_prototype(root, source, FORGE_SCREEN)
    return {
        "slots_per_tab": _slots_per_tab(screen, source),
        "rolls": [{"below_slot": _whole(step["below"]), "roll": step["value"]} for step in rolls["steps"]],
        "cards": [{"below_slot": _whole(step["below"]), "card": step["value"]} for step in cards],
        "more_than_bars": roll["more_than"],
        "exponent": roll["exponent"],
        "bonus_rounded_up": roll["rounded_up"],
        "bonus_divisor": divisor,
        "bonus_per_level": per_level,
        "bonus_upgrade": upgrade,
        "max_levels_list": _max_levels_list(screen, source),
    }


def _whole(value: float | None) -> int | None:
    return None if value is None else int(value)


def _bonus(node: Node, source: bytes) -> tuple[int, float]:
    """``N`` and ``D`` of ``1 + ForgeStats(N) / D``.

    Raises:
        FactNotFound: If the bonus is written another way.
    """
    node = unwrapped(node)
    shape = f"`{text_of(node, source)[:80]}` is not 1 + {STATS}(n) / d"
    if node.type != "binary_expression" or operator_of(node, source) != "+":
        raise FactNotFound(shape)
    one, ratio = unwrapped(field(node, "left")), unwrapped(field(node, "right"))
    if literal(one, source) != 1 or ratio.type != "binary_expression" or operator_of(ratio, source) != "/":
        raise FactNotFound(shape)
    call = unwrapped(field(ratio, "left"))
    if call.type != "call_expression" or not text_of(field(call, "function"), source).endswith(STATS):
        raise FactNotFound(shape)
    arguments = field(call, "arguments").named_children
    stat = literal(arguments[0], source) if len(arguments) == 1 else None
    divisor = literal(field(ratio, "right"), source)
    if not isinstance(stat, int) or isinstance(divisor, str):
        raise FactNotFound(shape)
    return stat, float(divisor)


def _stat(body: Node, source: bytes, stat: int) -> tuple[float, int]:
    """``k`` and ``U`` of the ``stat == e ? k * FurnaceLevels[U]`` arm of ``ForgeStats``.

    Raises:
        FactNotFound: If no arm answers ``stat``, or it is not a multiple of one
            upgrade's level.
    """
    for node in walk(body):
        if node.type != "ternary_expression":
            continue
        condition = unwrapped(field(node, "condition"))
        if condition.type != "binary_expression" or operator_of(condition, source) != "==":
            continue
        key = unwrapped(field(condition, "left"))
        if key.type != "number" or literal(key, source) != stat:
            continue
        product = unwrapped(field(node, "consequence"))
        if product.type != "binary_expression" or operator_of(product, source) != "*":
            break
        per_level = literal(field(product, "left"), source)
        upgrade = _furnace_level(field(product, "right"), source)
        if isinstance(per_level, str):
            break
        return float(per_level), upgrade
    raise FactNotFound(f"{STATS}({stat}) is not a multiple of one FurnaceLevels entry")


def _furnace_level(node: Node, source: bytes) -> int:
    """``U`` of ``c.asNumber(a.engine.getGameAttribute("FurnaceLevels")[U])``."""
    for one in walk(node):
        if one.type == "subscript_expression" and text_of(field(one, "object"), source).endswith(
            'getGameAttribute("FurnaceLevels")'
        ):
            index = literal(field(one, "index"), source)
            if isinstance(index, int):
                return index
    raise FactNotFound(f"`{text_of(node, source)[:80]}` reads no FurnaceLevels entry")


def _roll(prototype: Node, source: bytes) -> dict[str, Any]:
    """The comparison that drops a card, and the bar count it requires.

    Returns ``{"slot", "exponent", "rounded_up", "more_than"}``: the slot
    expression the roll's size is asked for, the power the bars are raised to,
    whether the bonus is rounded up, and the count the bars must exceed.

    Raises:
        FactNotFound: If there is not exactly one such comparison, or its parts
            are not the shape above.
    """
    found = [
        one["test"]
        for one in matches(
            prototype,
            '((binary_expression operator: ">") @test)',
        )
        if holds_token(one["test"], source, "CardChanceBONUS")
    ]
    if len(found) != 1:
        raise FactNotFound(f"{INVENTORY}: {len(found)} card rolls on CardChanceBONUS, not one")
    test = found[0]
    product, draw = unwrapped(field(test, "left")), unwrapped(field(test, "right"))
    shape = f"`{text_of(test, source)[:120]}` is not bonus * moved ^ p > randomInt(1, size)"
    if product.type != "binary_expression" or operator_of(product, source) != "*":
        raise FactNotFound(shape)
    bonus, power = unwrapped(field(product, "left")), unwrapped(field(product, "right"))
    rounded_up = bonus.type == "call_expression" and text_of(field(bonus, "function"), source) == "Math.ceil"
    if power.type != "call_expression" or text_of(field(power, "function"), source) != "Math.pow":
        raise FactNotFound(shape)
    base, exponent = field(power, "arguments").named_children
    moved = _moved(unwrapped(base), source)
    size = _draw_size(draw, source)
    return {
        "slot": _slot_asked(size, source),
        "exponent": float(_number(exponent, source)),
        "rounded_up": rounded_up,
        "more_than": _more_than(test, moved, source),
    }


def _moved(node: Node, source: bytes) -> str:
    """The bar count inside ``Math.max(0, count)``."""
    if node.type == "call_expression" and text_of(field(node, "function"), source) == "Math.max":
        arguments = field(node, "arguments").named_children
        if len(arguments) == 2 and literal(arguments[0], source) == 0:
            return text_of(unwrapped(arguments[1]), source)
    raise FactNotFound(f"`{text_of(node, source)[:80]}` is not Math.max(0, count)")


def _draw_size(node: Node, source: bytes) -> Node:
    """The upper bound of ``c.randomInt(1, 0 | size)``, which must start at 1."""
    node = unwrapped(node)
    if node.type == "call_expression" and text_of(field(node, "function"), source).endswith(".randomInt"):
        low, high = field(node, "arguments").named_children
        if literal(low, source) == 1:
            high = unwrapped(high)
            if high.type == "binary_expression" and operator_of(high, source) == "|":
                high = unwrapped(field(high, "right"))
            return high
    raise FactNotFound(f"`{text_of(node, source)[:80]}` is not randomInt(1, size)")


def _slot_asked(call: Node, source: bytes) -> str:
    """The slot of ``ForgeEtcDetails("CardChance", slot)``."""
    if call.type == "call_expression" and text_of(field(call, "function"), source).endswith(DETAILS):
        key, slot = field(call, "arguments").named_children
        if literal(key, source) == "CardChance":
            return text_of(unwrapped(slot), source)
    raise FactNotFound(f"`{text_of(call, source)[:80]}` is not {DETAILS}(\"CardChance\", slot)")


def _more_than(test: Node, moved: str, source: bytes) -> int:
    """``n`` of the ``n < moved`` the roll is conjoined with.

    Raises:
        FactNotFound: If the roll is not conjoined with exactly one such bound.
    """
    chain = test
    while chain.parent is not None and chain.parent.type in ("binary_expression", "parenthesized_expression"):
        if chain.parent.type == "binary_expression" and operator_of(chain.parent, source) != "&&":
            break
        chain = chain.parent
    bounds = set()
    for node in walk(chain):
        if node.type != "binary_expression" or operator_of(node, source) != "<":
            continue
        bound, subject = unwrapped(field(node, "left")), unwrapped(field(node, "right"))
        if bound.type == "number" and text_of(subject, source) == moved:
            bounds.add(literal(bound, source))
    if len(bounds) != 1:
        raise FactNotFound(f"the card roll is bounded below by {sorted(map(str, bounds))}, not one count")
    found = bounds.pop()
    if not isinstance(found, int):
        raise FactNotFound(f"the card roll's bar bound {found!r} is not a count")
    return found


def _cards(prototype: Node, source: bytes, slot: str) -> list[dict[str, Any]]:
    """Which card each slot drops: the threshold chain on ``slot`` that yields card ids.

    Raises:
        FactNotFound: If no chain, or more than one different chain, tests the slot.
    """
    found: dict[str, list[dict[str, Any]]] = {}
    for node in walk(prototype):
        if node.type != "ternary_expression" or slot not in text_of(field(node, "condition"), source):
            continue
        try:
            chain = threshold_chain(node, source)
        except FactNotFound:
            continue
        values = [step["value"] for step in chain["steps"]]
        if chain["reads"] == slot and all(isinstance(one, str) and one.startswith("Cards") for one in values):
            found[text_of(node, source)] = chain["steps"]
    if len(found) != 1:
        raise FactNotFound(f"{len(found)} different card choices test `{slot}`, not one")
    return next(iter(found.values()))


def _slots_per_tab(prototype: Node, source: bytes) -> int:
    """``n`` of the forge screen's ``ForgeIntervalProgress[t + n * MenuType2TabSelected]``.

    Raises:
        FactNotFound: If the screen indexes the slots by tab in no way, or in
            two different ways.
    """
    found = set()
    for one in matches(
        prototype,
        "((subscript_expression object: (_) @of index: (binary_expression) @at))",
    ):
        if not holds_token(one["of"], source, "ForgeIntervalProgress") \
                or not holds_token(one["at"], source, "MenuType2TabSelected"):
            continue
        for node in walk(one["at"]):
            if node.type == "binary_expression" and operator_of(node, source) == "*":
                width = literal(field(node, "left"), source)
                if "MenuType2TabSelected" in text_of(field(node, "right"), source):
                    found.add(width)
    if len(found) != 1:
        raise FactNotFound(f"the forge screen shows {sorted(map(str, found))} slots a tab, not one count")
    width = found.pop()
    if not isinstance(width, int):
        raise FactNotFound(f"the forge screen's slots a tab, {width!r}, is not a count")
    return width


def _max_levels_list(prototype: Node, source: bytes) -> int:
    """``N`` of the screen's ``FurnaceLevels[u] >= RANDOlist[N][u]``, the upgrades' caps.

    Raises:
        FactNotFound: If the screen caps the upgrades against no list, or two.
    """
    found = set()
    for one in matches(
        prototype,
        '((binary_expression operator: ">=") @cap)',
    ):
        if not written(one["cap"], source, ("FurnaceLevels",), (">=",), ("RANDOlist",)):
            continue
        for node in walk(field(one["cap"], "right")):
            if node.type == "subscript_expression" and text_of(field(node, "object"), source).endswith(
                ".RANDOlist"
            ):
                found.add(literal(field(node, "index"), source))
    if len(found) != 1:
        raise FactNotFound(f"the forge upgrades are capped by RANDOlist {sorted(map(str, found))}, not one")
    index = found.pop()
    if not isinstance(index, int):
        raise FactNotFound(f"the forge upgrades' cap list {index!r} is not an index")
    return index


def _number(node: Node, source: bytes) -> float:
    value = literal(node, source)
    if isinstance(value, str):
        raise FactNotFound(f"`{value}` is not a number")
    return value


class Roll(Model):
    """One of ``ForgeCardDropRecord.rolls``."""

    below_slot: int | None
    roll: int | float


class Card(Model):
    """One of ``ForgeCardDropRecord.cards``."""

    below_slot: int | None
    card: str


class ForgeCardDropRecord(Model):
    """The ``forge_card_drop`` record."""

    slots_per_tab: int
    rolls: list[Roll]
    cards: list[Card]
    more_than_bars: int
    exponent: float
    bonus_rounded_up: bool
    bonus_divisor: float
    bonus_per_level: float
    bonus_upgrade: int
    max_levels_list: int


FORGE_CARD_DROP = Fact(
    name="forge_card_drop",
    at=WHOLE_FILE,
    about="what taking bars out of a forge slot rolls for a card, by slot and bars moved",
    read=read_forge_card_drop,
    gives=ForgeCardDropRecord,
)
