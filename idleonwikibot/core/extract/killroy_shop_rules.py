"""Killroy's Skull Shop as its code runs it: tiers, bonuses, display and readers.

``SkullShopDesc`` holds each offer's text, price and drop. Everything else the
shop does is code in its behaviour (``scripts.ActorEvents_122``) and in the
dispatch functions:

- **the bonus rule**, ``RandomEvent("KillroyBonuses", t)``, a ternary over
  ``t`` that turns a purchase count kept in ``OptionsListAccount`` into a bonus;
- **the tiers**: the shop's second and third rows of offers are clickable only
  when ``RiftStuff("KillroyXtra")`` or ``RiftStuff("KillroyXtra2")`` is 1, and
  the click adds the row's first offer to the column clicked;
- **the purchases**: ``N == this._Qinfo[7] ? OLA[s] = OLA[s] + 1``, which ties
  offer ``N`` to slot ``s``, and through the slot to its bonus;
- **the display**: ``replace(this._DummyText2, "{", "" + term)`` per offer,
  where ``term`` rounds the bonus the way the shop prints it;
- **the readers**: every other call of the bonus rule, with the term the game
  writes around it.

**A reader is recorded with the term around the call, not with a verdict.**
``Math.max(1, v)`` and ``(1 + v / 100)`` are the term; whether the value is
summed with others, and whether that sum is divided by 100, is ``sum``. The
repository runs the term and decides whether the reader agrees with what the
shop prints. Two readers of row 16 and 17 read a multiplier as a percentage;
that is the game's, and nothing here corrects it.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    account_slot,
    behaviour_prototypes,
    literal,
    matches,
    place_of,
    raised_by,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.code_shapes import bare, conjuncts, field, operator_of
from idleonwikibot.core.extract.facts import Fact, FactNotFound, Record, walk
from idleonwikibot.core.extract.rule_expressions import branch_rule
from idleonwikibot.core.extract.table_rules import function_body

#: The shop's behaviour: its clicks, purchases and text.
SHOP = "scripts.ActorEvents_122"

#: The dispatch key of the bonus rule, in ``_customBlock_RandomEvent``.
BONUSES = "KillroyBonuses"

#: The ``RiftStuff`` keys that open the shop's second and third rows.
TIER_KEYS = ("KillroyXtra", "KillroyXtra2")

#: What the shop compares an offer's index with: ``N == this._Qinfo[7]``.
SELECTED = "this._Qinfo[7]"


def read_killroy_shop(root: Node, source: bytes) -> Record:
    """The rules above, as named fields.

    Raises:
        FactNotFound: If any part is missing or not in the shape above.
    """
    prototypes = behaviour_prototypes(root, source)
    if SHOP not in prototypes:
        raise FactNotFound(f"no prototype declared for {SHOP}")
    shop = prototypes[SHOP]
    rift = function_body(root, source, "RiftStuff")
    return {
        "bonus": branch_rule(function_body(root, source, "RandomEvent"), source, BONUSES),
        "tiers": {key: branch_rule(rift, source, key) for key in TIER_KEYS},
        "tier_first_offers": _tier_first_offers(shop, source),
        "purchases": _purchases(shop, source),
        "shown": _shown(shop, source),
        "readers": _readers(root, shop, prototypes, source),
        "candy": _candy(shop, source),
    }


def _offer(node: Node, source: bytes) -> int | None:
    """``N`` of the ``N == this._Qinfo[7]`` that guards ``node``, or None.

    Climbs from ``node`` and takes the first ternary whose consequence holds it,
    or ``&&`` whose right side does, with that conjunct in its condition.
    """
    current = node
    while current.parent is not None:
        parent = current.parent
        condition: Node | None = None
        if parent.type == "ternary_expression" and parent.child_by_field_name("consequence") == current:
            condition = parent.child_by_field_name("condition")
        elif (
            parent.type == "binary_expression"
            and operator_of(parent, source) == "&&"
            and parent.child_by_field_name("right") == current
        ):
            condition = parent.child_by_field_name("left")
        if condition is not None:
            for one in conjuncts(condition, source):
                if one.type == "binary_expression" and operator_of(one, source) == "==":
                    left, right = unwrapped(field(one, "left")), unwrapped(field(one, "right"))
                    if left.type == "number" and text_of(right, source).endswith(SELECTED):
                        value = literal(left, source)
                        if isinstance(value, int):
                            return value
        current = parent
    return None


def _tier_first_offers(shop: Node, source: bytes) -> dict[str, int]:
    """The first offer of each tier's row: the ``+ N`` its click adds.

    Raises:
        FactNotFound: If a tier key has no click, or clicks of two offsets.
    """
    found: dict[str, set[int]] = {key: set() for key in TIER_KEYS}
    for one in matches(shop, '((if_statement condition: (_) @test) @if (#match? @test "KillroyXtra"))'):
        test = text_of(one["test"], source)
        key = next((k for k in reversed(TIER_KEYS) if f'"{k}"' in test), None)
        consequence = one["if"].child_by_field_name("consequence")
        if key is None or consequence is None:
            continue
        for node in walk(consequence):
            if (
                node.type == "assignment_expression"
                and text_of(field(node, "left"), source) == "this._DummyRepeatIndex"
                and "getMouseX" in text_of(field(node, "right"), source)
            ):
                found[key].add(_added_offset(field(node, "right"), source))
    for key, offsets in found.items():
        if len(offsets) != 1:
            raise FactNotFound(f"{SHOP}: the {key} row is clicked at offsets {sorted(offsets)}, not one")
    return {key: offsets.pop() for key, offsets in found.items()}


def _added_offset(node: Node, source: bytes) -> int:
    """``N`` of ``Math.round(column + N)``."""
    node = unwrapped(node)
    if node.type == "call_expression":
        arguments = field(node, "arguments").named_children
        if len(arguments) == 1:
            node = unwrapped(arguments[0])
    if node.type == "binary_expression" and operator_of(node, source) == "+":
        value = literal(field(node, "right"), source)
        if isinstance(value, int):
            return value
    raise FactNotFound(f"`{text_of(node, source)[:80]}` is not a column plus an offer offset")


def _purchases(shop: Node, source: bytes) -> list[dict[str, Any]]:
    """Each offer that adds 1 to an account slot, with any chance it is made at.

    A purchase inside ``K > c.randomInt(1, N) ? ...`` is made with chance
    ``(K - 1) / N``; inside ``B > OLA[s] ? ...``, only while the slot is below
    ``B``. Offers whose purchase is not a ``+ 1`` are not listed.
    """
    found: dict[tuple[int, int, float, int | None], None] = {}
    for node in walk(shop):
        if node.type != "assignment_expression":
            continue
        slot = account_slot(field(node, "left"), source)
        if slot is None or raised_by(field(node, "right"), slot, source) != 1:
            continue
        offer = _offer(node, source)
        if offer is None:
            continue
        chance, below = _purchase_guards(node, slot, source)
        found[(offer, slot, chance, below)] = None
    return [
        {"offer": offer, "slot": slot, "chance": chance, "while_below": below}
        for offer, slot, chance, below in sorted(found, key=lambda one: (one[0], one[2]))
    ]


def _purchase_guards(node: Node, slot: int, source: bytes) -> tuple[float, int | None]:
    """The chance and the slot bound of the ternaries between ``node`` and its offer."""
    chance, below = 1.0, None
    current = node
    while current.parent is not None:
        parent = current.parent
        if parent.type == "ternary_expression" and parent.child_by_field_name("consequence") == current:
            test = unwrapped(field(parent, "condition"))
            if test.type == "binary_expression" and operator_of(test, source) == ">":
                bound, subject = unwrapped(field(test, "left")), unwrapped(field(test, "right"))
                draw = _draw(subject, source)
                if bound.type == "number" and draw is not None:
                    chance *= (float(literal(bound, source)) - draw[0]) / (draw[1] - draw[0] + 1)
                elif bound.type == "number" and account_slot(bare(subject), source) == slot:
                    value = literal(bound, source)
                    below = int(value) if not isinstance(value, str) else None
            if SELECTED in text_of(test, source):
                break
        current = parent
    return chance, below


def _draw(node: Node, source: bytes) -> tuple[int, int] | None:
    """``(low, high)`` of ``c.randomInt(low, high)``, or None."""
    if node.type == "call_expression" and text_of(field(node, "function"), source).endswith(".randomInt"):
        low, high = (literal(one, source) for one in field(node, "arguments").named_children)
        if isinstance(low, int) and isinstance(high, int):
            return low, high
    return None


def _bonus_calls(root: Node) -> list[Node]:
    return [
        one["call"]
        for one in matches(
            root,
            '((call_expression function: (member_expression property: (property_identifier) @f)'
            ' arguments: (arguments . (string (string_fragment) @key))) @call'
            ' (#eq? @f "_customBlock_RandomEvent") (#eq? @key "KillroyBonuses"))',
        )
    ]


def _which(call: Node, source: bytes) -> int:
    """``t`` of ``RandomEvent("KillroyBonuses", t, ...)``."""
    arguments = field(call, "arguments").named_children
    value = literal(arguments[1], source) if len(arguments) > 1 else None
    if not isinstance(value, int):
        raise FactNotFound(f"`{text_of(call, source)[:80]}` asks for no literal bonus")
    return value


def _shown(shop: Node, source: bytes) -> list[dict[str, Any]]:
    """Per offer, the term the shop prints in place of its mark, and any text it swaps in.

    ``text`` is set where the shop replaces the offer's own second line before
    filling it (``this._DummyText2 = "Multiplier_by_+}x"``), with ``first_line``
    beside it; ``from_count`` is the ``B <= OLA[s]`` the swap waits for.

    Raises:
        FactNotFound: If a call is not inside a ``replace`` of a mark, or an
            offer is printed two ways.
    """
    found: dict[int, dict[str, Any]] = {}
    for call in _bonus_calls(shop):
        replace = call.parent
        while replace is not None and not (
            replace.type == "call_expression"
            and text_of(field(replace, "function"), source).endswith(".replace")
        ):
            replace = replace.parent
        if replace is None:
            raise FactNotFound(f"{SHOP}: `{text_of(call, source)[:80]}` is printed by no replace")
        _target, mark, value = field(replace, "arguments").named_children
        offer = _offer(replace, source)
        if offer is None:
            raise FactNotFound(f"{SHOP}: `{text_of(replace, source)[:80]}` belongs to no offer")
        entry = {
            "offer": offer,
            "bonus": _which(call, source),
            "mark": literal(mark, source),
            "term": _concatenated(value, source),
            **_swapped_text(replace, offer, source),
        }
        if found.setdefault(offer, entry) != entry:
            raise FactNotFound(f"{SHOP}: offer {offer} is printed two ways")
    return [found[offer] for offer in sorted(found)]


def _concatenated(node: Node, source: bytes) -> str:
    """``term`` of ``"" + term``."""
    node = unwrapped(node)
    if (
        node.type == "binary_expression"
        and operator_of(node, source) == "+"
        and literal(field(node, "left"), source) == ""
    ):
        return text_of(unwrapped(field(node, "right")), source)
    raise FactNotFound(f"`{text_of(node, source)[:80]}` is not \"\" + term")


def _swapped_text(replace: Node, offer: int, source: bytes) -> dict[str, Any]:
    sequence = replace.parent
    while sequence is not None and sequence.type in ("assignment_expression", "parenthesized_expression"):
        sequence = sequence.parent
    if sequence is None or sequence.type != "sequence_expression":
        return {"text": None, "first_line": None, "from_count": None}
    lines: dict[str, str] = {}
    for node in walk(sequence):
        if node.type == "assignment_expression" and unwrapped(field(node, "right")).type == "string":
            name = text_of(field(node, "left"), source).removeprefix("this.")
            value = literal(field(node, "right"), source)
            if isinstance(value, str):
                lines[name] = value
    if "_DummyText2" not in lines:
        return {"text": None, "first_line": None, "from_count": None}
    return {
        "text": lines["_DummyText2"],
        "first_line": lines.get("_DummyText"),
        "from_count": _from_count(sequence, offer, source),
    }


def _from_count(node: Node, offer: int, source: bytes) -> int:
    """``B`` of the ``B <= OLA[s]`` conjoined with the offer's test above ``node``."""
    current = node
    while current.parent is not None:
        parent = current.parent
        if parent.type == "ternary_expression" and parent.child_by_field_name("consequence") == current:
            for one in conjuncts(field(parent, "condition"), source):
                if one.type == "binary_expression" and operator_of(one, source) == "<=":
                    bound = unwrapped(field(one, "left"))
                    if bound.type == "number" and account_slot(bare(field(one, "right")), source):
                        value = literal(bound, source)
                        if isinstance(value, int):
                            return value
        current = parent
    raise FactNotFound(f"{SHOP}: offer {offer}'s swapped text waits on no count")


def _readers(root: Node, shop: Node, prototypes: dict[str, Node], source: bytes) -> list[dict[str, Any]]:
    """Every call of the bonus rule outside the shop, with the term around it.

    Two calls of one function that read the bonus the same way are one reader:
    ``NextCropChance`` reads it once for the farm's total and once per plot.

    Raises:
        FactNotFound: If no call reads the rule outside the shop.
    """
    found: dict[tuple[int, str, str, str], None] = {}
    for call in _bonus_calls(root):
        if shop.start_byte <= call.start_byte < shop.end_byte:
            continue
        term = _term(call, source)
        place = _place(prototypes, call, source)
        found[(_which(call, source), place, text_of(term, source), _sum(term, source))] = None
    if not found:
        raise FactNotFound(f"no call of {BONUSES} outside the shop")
    return [
        {"bonus": bonus, "place": place, "term": term, "sum": summed}
        for bonus, place, term, summed in sorted(found)
    ]


def _term(call: Node, source: bytes) -> Node:
    """The call with the wrappers the game reads it through.

    ``Math.max(k, v)``, ``Math.min(k, v)``, ``v / 100`` and ``1 + v / 100``
    are kept, with any parentheses around them; a sum or a product is not.
    """
    node = call
    while node.parent is not None:
        parent = node.parent
        if parent.type == "parenthesized_expression":
            node = parent
            continue
        if parent.type == "arguments" and parent.parent is not None:
            caller = parent.parent
            arguments = parent.named_children
            if (
                text_of(field(caller, "function"), source) in ("Math.max", "Math.min")
                and len(arguments) == 2
                and arguments[1] == node
                and unwrapped(arguments[0]).type == "number"
            ):
                node = caller
                continue
        if parent.type == "binary_expression":
            right = unwrapped(field(parent, "right"))
            left = unwrapped(field(parent, "left"))
            if operator_of(parent, source) == "/" and field(parent, "left") == node and right.type == "number":
                node = parent
                continue
            if (
                operator_of(parent, source) == "+"
                and field(parent, "right") == node
                and left.type == "number"
                and literal(left, source) == 1
                and "/" in text_of(node, source)
            ):
                node = parent
                continue
        break
    return node


def _sum(term: Node, source: bytes) -> str:
    """``"none"``, ``"percent"`` where the sum is divided by 100, or ``"plain"``."""
    node, summed = term, False
    while node.parent is not None:
        parent = node.parent
        if parent.type == "parenthesized_expression":
            node = parent
            continue
        if parent.type == "binary_expression" and operator_of(parent, source) == "+":
            summed, node = True, parent
            continue
        break
    if not summed:
        return "none"
    above = node.parent
    if (
        above is not None
        and above.type == "binary_expression"
        and operator_of(above, source) == "/"
        and field(above, "left") == node
        and literal(field(above, "right"), source) == 100
    ):
        return "percent"
    return "plain"


def _place(prototypes: dict[str, Node], call: Node, source: bytes) -> str:
    """``Block.Key`` for a call inside a dispatch branch, else the method holding it."""
    block = place_of(prototypes, call, source).split("_customBlock_")[-1]
    current = call
    while current.parent is not None:
        parent = current.parent
        if parent.type == "if_statement" and parent.child_by_field_name("consequence") == current:
            key = _dispatch_key(field(parent, "condition"), source)
            if key is not None:
                return f"{block}.{key}"
        current = parent
    return block


def _dispatch_key(condition: Node, source: bytes) -> str | None:
    """``K`` of ``"K" == e``."""
    test = unwrapped(condition)
    if test.type == "binary_expression" and operator_of(test, source) == "==":
        key = unwrapped(field(test, "left"))
        if key.type == "string" and unwrapped(field(test, "right")).type == "identifier":
            value = literal(key, source)
            return value if isinstance(value, str) else None
    return None


def _candy(shop: Node, source: bytes) -> dict[str, Any]:
    """How a dropped item's ``#`` is filled: ``p > random ? randomInt(a, b) : randomInt(c, d)``.

    Raises:
        FactNotFound: If no ternary, or two different ones, fill it.
    """
    found = set()
    for one in matches(shop, '((ternary_expression condition: (_) @test) @pick (#match? @pick "\\"#\\""))'):
        test = unwrapped(one["test"])
        if test.type != "binary_expression" or operator_of(test, source) != ">":
            continue
        if not text_of(field(test, "right"), source).endswith(".randomFloat()"):
            continue
        ranges = []
        for side in ("consequence", "alternative"):
            draws = [
                _draw(node, source)
                for filled in _hash_fills(field(one["pick"], side), source)
                for node in walk(filled)
                if node.type == "call_expression" and _draw(node, source) is not None
            ]
            if len(draws) != 1 or draws[0] is None:
                break
            ranges.append(draws[0])
        if len(ranges) == 2:
            chance = literal(field(test, "left"), source)
            found.add((float(chance) if not isinstance(chance, str) else -1.0, ranges[0], ranges[1]))
    if len(found) != 1:
        raise FactNotFound(f"{SHOP}: {len(found)} ways to fill an item's #, not one")
    chance, likely_not, otherwise = found.pop()
    return {"chance": chance, "then": list(likely_not), "otherwise": list(otherwise)}


def _hash_fills(node: Node, source: bytes) -> list[Node]:
    """The third argument of every ``replace(text, "#", fill)`` under ``node``."""
    found = []
    for call in walk(node):
        if call.type != "call_expression" or not text_of(field(call, "function"), source).endswith(".replace"):
            continue
        arguments = field(call, "arguments").named_children
        if len(arguments) == 3 and unwrapped(arguments[1]).type == "string" and literal(arguments[1], source) == "#":
            found.append(arguments[2])
    return found


KILLROY_SHOP = Fact(
    name="killroy_shop",
    block=None,
    about="Killroy's Skull Shop: its tiers, bonus rule, purchases, printed terms and readers",
    read=read_killroy_shop,
)
