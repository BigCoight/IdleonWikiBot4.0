"""How Spelunking's Auto button plays a delve, which the game keeps in code.

**When it can be used**, ``_customBlock_Spelunk("CanWeUseAUTO")``::

    (1 == Spelunk("ShopUpgBonus", 12, 0) || 1 <= GemItemsPurchased[43])
        && 15 <= OptionsListAccount[478]

**How fast it acts.** The cave's behaviour (``scripts.ActorEvents_713``) runs
this on every engine update, ``STEP_SIZE`` milliseconds apart::

    1 == autoOn && ... && (counter = Math.round(counter - (1 + (tier + Math.floor(tier / 4)))),
                           -35 > counter)

and, when it holds, resets the counter to 0 and acts once. Using an elixir sets
the counter to ``after_elixir`` instead, and uncovering the hole to the next
depth sets it to ``after_hole``. The tier counts clicks past the first, up to
the Super Auto Mode purchases (``tier < GemItemsPurchased[43]``).

**What one action is**, all inside that ``if``: the elixir slots are checked in
order and the first elixir whose rule holds is used; otherwise the tool swings
at the best of ``spot_tries`` random grid cells, the one with the most objects
within the tool's reach (``Spelunky[reach_list]``), and steps down to a
cheaper tool when that best spot holds fewer objects than the tool's stamina
cost (``Spelunky[cost_list]``); once the hole is found it descends, after every
object is broken when ``OptionsListAccount[full_clear_option]`` is on.

The elixirs' rules are read by :mod:`core.extract.spelunking_auto_elixirs`.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    behaviour_prototype,
    branch_value,
    literal,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.code_shapes import (
    attribute_index,
    bare,
    field,
    loop_test,
    operator_of,
    statement_of,
)
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record, walk
from idleonwikibot.core.extract.spelunking_auto_elixirs import elixir_rules
from idleonwikibot.facts.world7.table_rules import function_body
from idleonwikibot.models._core.base import Model

#: The cave's behaviour: the delve, its Auto button and its elixirs.
CAVE = "scripts.ActorEvents_713"

#: The dispatch function answering Spelunking's account-wide questions.
SPELUNK = "Spelunk"

def read_spelunking_auto_mode(root: Node, source: bytes) -> Record:
    """The rule above, as named fields.

    Raises:
        FactNotFound: If any part is missing or not the shape above.
    """
    spelunk = function_body(root, source, SPELUNK)
    unlock = _unlock(branch_value(spelunk, source, "CanWeUseAUTO"), source)
    cave = behaviour_prototype(root, source, CAVE)
    tick, body = _tick(cave, source)
    if _tier_cap(cave, source, tick["tier"]) != unlock["gem_item"]:
        raise FactNotFound("the Auto button's tiers are capped by another gem purchase than unlocks it")
    elixirs = elixir_rules(body, cave, source)
    return {
        **unlock,
        "full_clear_option": _option(branch_value(spelunk, source, "AutoFullClearNECESSARY"), source),
        "update_ms": _step_size(root, source),
        "step_base": tick["base"],
        "extra_step_every": tick["every"],
        "acts_below": tick["below"],
        **_resets(cave, source, tick["counter"]),
        **_search(body, source),
        "elixirs": elixirs,
    }


def _unlock(node: Node, source: bytes) -> dict[str, int]:
    """The shop upgrade, gem purchase and tutorial step ``CanWeUseAUTO`` reads.

    Raises:
        FactNotFound: If the answer is not ``(shop || gem) && tutorial ? 1 : 0``.
    """
    node = unwrapped(node)
    test = unwrapped(field(node, "condition")) if node.type == "ternary_expression" else node
    shape = f"`{text_of(test, source)[:120]}` is not (shop || gem) && tutorial"
    if test.type != "binary_expression" or operator_of(test, source) != "&&":
        raise FactNotFound(shape)
    either, tutorial = unwrapped(field(test, "left")), unwrapped(field(test, "right"))
    if either.type != "binary_expression" or operator_of(either, source) != "||":
        raise FactNotFound(shape)
    shop = _call_number(unwrapped(field(either, "left")), source, "ShopUpgBonus")
    gem = attribute_index(unwrapped(field(either, "right")), source, "GemItemsPurchased")
    steps = literal(field(tutorial, "left"), source) if tutorial.type == "binary_expression" else None
    option = attribute_index(field(tutorial, "right"), source, "OptionsListAccount")
    if not isinstance(steps, int) or operator_of(tutorial, source) != "<=":
        raise FactNotFound(shape)
    return {"shop_upgrade": shop, "gem_item": gem, "tutorial_option": option, "tutorial_steps": steps}


def _option(node: Node, source: bytes) -> int:
    """The account option ``1 == OptionsListAccount[n] ? 1 : 0`` reads."""
    return attribute_index(unwrapped(node), source, "OptionsListAccount")


def _step_size(root: Node, source: bytes) -> int:
    """The engine's ``STEP_SIZE``: the milliseconds between two updates.

    Raises:
        FactNotFound: If it is set to anything but one whole number.
    """
    found = {
        literal(one["v"], source)
        for one in matches(
            root,
            "((assignment_expression left: (member_expression property: (property_identifier) @p)"
            ' right: (number) @v) (#eq? @p "STEP_SIZE"))',
        )
    }
    if len(found) != 1:
        raise FactNotFound(f"STEP_SIZE is set to {sorted(map(str, found))}, not one value")
    step = found.pop()
    if not isinstance(step, int):
        raise FactNotFound(f"STEP_SIZE {step!r} is not whole milliseconds")
    return step


def _tick(cave: Node, source: bytes) -> tuple[dict[str, Any], Node]:
    """The counter's update and test, and the body it runs when the test holds.

    Returns ``{"counter", "tier", "base", "every", "below"}`` and the ``if``'s
    consequence: ``counter = Math.round(counter - (base + (tier + Math.floor(tier
    / every))))`` then ``below > counter``.

    Raises:
        FactNotFound: If the cave runs no such counter, or two.
    """
    found = []
    for node in walk(cave):
        if node.type != "sequence_expression" or len(node.named_children) != 2:
            continue
        update, test = (unwrapped(one) for one in node.named_children)
        if update.type != "assignment_expression" or test.type != "binary_expression":
            continue
        counter = text_of(bare(field(update, "left")), source)
        if operator_of(test, source) != ">" or text_of(bare(field(test, "right")), source) != counter:
            continue
        below = literal(field(test, "left"), source)
        if isinstance(below, str) or below >= 0:
            continue
        found.append((node, {"counter": counter, "below": below, **_step(update, source, counter)}))
    if len(found) != 1:
        raise FactNotFound(f"{CAVE} runs {len(found)} Auto counters, not one")
    node, tick = found[0]
    statement = node
    while statement.parent is not None and statement.type != "if_statement":
        statement = statement.parent
    return tick, field(statement, "consequence")


def _step(update: Node, source: bytes, counter: str) -> dict[str, Any]:
    """``tier``, ``base`` and ``every`` of ``counter = Math.round(counter - (base + (tier + floor(tier / every))))``."""
    shape = f"`{text_of(update, source)[:120]}` is not the Auto counter's step"
    rounded = unwrapped(field(update, "right"))
    if rounded.type != "call_expression" or text_of(field(rounded, "function"), source) != "Math.round":
        raise FactNotFound(shape)
    (difference,) = field(rounded, "arguments").named_children
    difference = unwrapped(difference)
    if operator_of(difference, source) != "-" or text_of(bare(field(difference, "left")), source) != counter:
        raise FactNotFound(shape)
    total = unwrapped(field(difference, "right"))
    if total.type != "binary_expression" or operator_of(total, source) != "+":
        raise FactNotFound(shape)
    base = literal(field(total, "left"), source)
    grown = unwrapped(field(total, "right"))
    if grown.type != "binary_expression" or operator_of(grown, source) != "+":
        raise FactNotFound(shape)
    tier = text_of(bare(field(grown, "left")), source)
    floor = unwrapped(field(grown, "right"))
    if floor.type != "call_expression" or text_of(field(floor, "function"), source) != "Math.floor":
        raise FactNotFound(shape)
    (share,) = field(floor, "arguments").named_children
    share = unwrapped(share)
    if operator_of(share, source) != "/" or text_of(bare(field(share, "left")), source) != tier:
        raise FactNotFound(shape)
    every = literal(field(share, "right"), source)
    if not isinstance(base, int) or not isinstance(every, int):
        raise FactNotFound(shape)
    return {"tier": tier, "base": base, "every": every}


def _tier_cap(cave: Node, source: bytes, tier: str) -> int:
    """The gem purchase the button's ``tier < GemItemsPurchased[n]`` click compares."""
    found = set()
    for node in walk(cave):
        if node.type != "binary_expression" or operator_of(node, source) != "<":
            continue
        right = field(node, "right")
        if text_of(bare(field(node, "left")), source) == tier and "GemItemsPurchased" in text_of(right, source):
            found.add(attribute_index(unwrapped(right), source, "GemItemsPurchased"))
    if len(found) != 1:
        raise FactNotFound(f"the Auto tier is capped by gem purchases {sorted(found)}, not one")
    return found.pop()


def _resets(cave: Node, source: bytes, counter: str) -> dict[str, int]:
    """What the counter is set to after an elixir and after the hole is uncovered.

    The elixir's is set beside the call that uses one (``_TRIGGEREDtext = "b" +
    slot``); the hole's beside the exit rock's picture (``CaveRockExit``).

    Raises:
        FactNotFound: If either is not set exactly once, to a literal.
    """
    found: dict[str, set[int]] = {"after_elixir": set(), "after_hole": set()}
    for node in walk(cave):
        if node.type != "assignment_expression" or text_of(field(node, "left"), source) != counter:
            continue
        value = unwrapped(field(node, "right"))
        if value.type not in ("number", "unary_expression") or literal(value, source) == 0:
            # 0 is the reset on acting, which the counter's test already implies.
            continue
        near = statement_of(node)
        text = text_of(near, source)
        if '_TRIGGEREDtext="b"+' in text:
            found["after_elixir"].add(int(literal(value, source)))
        elif '"CaveRockExit"' in text:
            found["after_hole"].add(int(literal(value, source)))
    for name, values in found.items():
        if len(values) != 1:
            raise FactNotFound(f"the Auto counter's {name} is {sorted(values)}, not one value")
    return {name: values.pop() for name, values in found.items()}


def _search(body: Node, source: bytes) -> dict[str, int]:
    """The spots tried, the grid's cells, and the tool lists the swing reads.

    Raises:
        FactNotFound: If the body holds not exactly one search loop, or reads
            not exactly one reach list and one cost list.
    """
    loops = set()
    for node in walk(body):
        if node.type != "for_statement":
            continue
        test = loop_test(node)
        if test is None or test.type != "binary_expression" or operator_of(test, source) != ">":
            continue
        for call in walk(field(node, "body")):
            if call.type == "call_expression" and text_of(field(call, "function"), source).endswith(".randomInt"):
                low, high = field(call, "arguments").named_children
                if literal(low, source) == 0:
                    loops.add((literal(field(test, "left"), source), int(literal(high, source)) + 1))
    if len(loops) != 1:
        raise FactNotFound(f"the Auto action searches {sorted(map(str, loops))}, not one way")
    tries, cells = loops.pop()
    return {
        "spot_tries": int(tries),
        "grid_cells": cells,
        "reach_list": _tool_list(body, source, "<="),
        "cost_list": _tool_list(body, source, "<"),
    }


def _tool_list(body: Node, source: bytes, operator: str) -> int:
    """``n`` of every ``x <operator> Spelunky[n][tool]`` in the action."""
    found = set()
    for node in walk(body):
        if node.type != "binary_expression" or operator_of(node, source) != operator:
            continue
        right = bare(field(node, "right"))
        inner = right.child_by_field_name("object") if right.type == "subscript_expression" else None
        if inner is None or inner.type != "subscript_expression":
            continue
        if text_of(field(inner, "object"), source).endswith(".h.Spelunky"):
            found.add(literal(field(inner, "index"), source))
    if len(found) != 1:
        raise FactNotFound(f"the Auto swing compares {operator} Spelunky lists {sorted(map(str, found))}, not one")
    index = found.pop()
    if not isinstance(index, int):
        raise FactNotFound(f"the Auto swing's tool list {index!r} is not an index")
    return index


def _call_number(node: Node, source: bytes, key: str) -> int:
    """``n`` of ``1 == Spelunk(key, n, 0)``."""
    for call in walk(node):
        if call.type == "call_expression" and text_of(field(call, "function"), source).endswith(SPELUNK):
            arguments = field(call, "arguments").named_children
            if len(arguments) >= 2 and literal(arguments[0], source) == key:
                found = literal(arguments[1], source)
                if isinstance(found, int):
                    return found
    raise FactNotFound(f"`{text_of(node, source)[:80]}` does not ask {SPELUNK}({key!r}, n)")


class Elixir(Model):
    """One of ``SpelunkingAutoModeRecord.elixirs``."""

    elixir: int
    when: str
    effect: int | None = None
    source: str | None = None
    fraction: float | None = None
    decay_base: int | None = None
    decay_quantity: int | None = None
    chance: float | None = None
    cells: int | None = None
    not_while_effect: int | None = None


class SpelunkingAutoModeRecord(Model):
    """The ``spelunking_auto_mode`` record."""

    shop_upgrade: int
    gem_item: int
    tutorial_option: int
    tutorial_steps: int
    full_clear_option: int
    update_ms: int
    step_base: int
    extra_step_every: int
    acts_below: int
    after_elixir: int
    after_hole: int
    spot_tries: int
    grid_cells: int
    reach_list: int
    cost_list: int
    elixirs: list[Elixir]


SPELUNKING_AUTO_MODE = Fact(
    name="spelunking_auto_mode",
    at=WHOLE_FILE,
    about="when Spelunking's Auto button acts, how fast by tier, and which elixirs it uses when",
    read=read_spelunking_auto_mode,
    gives=SpelunkingAutoModeRecord,
)
