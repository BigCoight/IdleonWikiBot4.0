"""Which elixir Spelunking's Auto button uses when, read from the cave's code.

One action of Auto (:mod:`facts.world_7.spelunking.spelunking_auto_mode`) first walks the
five elixir slots in order and uses the first elixir whose rule holds. Each
rule is an ``&&`` chain on the slot's elixir (``Spelunk[7][slot]``); a rule
that waits on a flag is paired here with what raises the flag.

**Each rule is read by its shape**, and a shape not listed in :func:`_rule` is
refused: a new rule would otherwise be published as one of the old ones. An
elixir no rule tests is never used by Auto.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.code_shapes import (
    bare,
    chain_of,
    conjuncts,
    field,
    loop_test,
    operator_of,
)
from idleonwikibot.core.extract.facts import FactNotFound, walk
from idleonwikibot.core.extract.game_values import Json

#: The dispatch function answering Spelunking's account-wide questions.
SPELUNK = "Spelunk"

#: The attribute an elixir slot's elixir is read from, ``Spelunk[7][slot]``.
EQUIPPED = 'a.engine.getGameAttribute("Spelunk")'


def _equipped(node: Node, source: bytes) -> bool:
    """Whether ``node`` reads an elixir slot's elixir, however the slot is named."""
    if node.type != "subscript_expression":
        return False
    slot, held = node.child_by_field_name("index"), node.child_by_field_name("object")
    if slot is None or slot.type not in {"identifier", "number"} or held is None or held.type != "subscript_expression":
        return False
    seven, owner = held.child_by_field_name("index"), held.child_by_field_name("object")
    return seven is not None and text_of(seven, source) == "7" and owner is not None and text_of(owner, source) == EQUIPPED


#: The cave's list of per-delve flags, one per elixir rule that waits on one.
FLAGS = "this._GenINFO[110]"

#: The cave's list of running elixir effects, one per elixir.
EFFECTS = "this._GenINFO[107]"


def elixir_rules(body: Node, cave: Node, source: bytes) -> list[Json]:
    """Each elixir the action ``body`` tests, with its rule and its flag's source.

    Raises:
        FactNotFound: If a rule or a flag's source is not a shape read here.
    """
    flags = _flag_sources(cave, source)
    return [_with_source(rule, flags) for rule in _elixirs(body, source)]


def _elixirs(body: Node, source: bytes) -> list[dict[str, Any]]:
    """Each elixir the action tests, with its rule, in elixir order.

    Raises:
        FactNotFound: If an elixir is tested in a shape :func:`_rule` does not read.
    """
    rules: dict[int, dict[str, Any]] = {}
    for node in walk(body):
        if node.type != "binary_expression" or operator_of(node, source) not in ("==", "!="):
            continue
        if not _equipped(bare(field(node, "right")), source):
            continue
        elixir = literal(field(node, "left"), source)
        if not isinstance(elixir, int) or elixir < 0:
            continue
        rules[elixir] = {"elixir": elixir, **_rule(node, source)}
    if not rules:
        raise FactNotFound("the Auto action tests no elixir")
    return [rules[one] for one in sorted(rules)]


def _rule(test: Node, source: bytes) -> dict[str, Any]:
    """What one elixir's test is joined with, by shape.

    - ``N != X && M != X || (use)``: used whenever one is held (``always``);
    - ``if (..., N == X) { ... stamina > f * crew ... }``: once the stamina used
      passes ``f`` of the crew's (``stamina``);
    - ``N == X && 0 == effects[n] && (use)``: while its effect is not running
      (``inactive``);
    - ``N == X && 1 == flags[k] && (flags[k] = 0, use)``, with or without a
      running effect it waits out: once per raising of flag ``k`` (``flag``);
    - ``N == X && 1 == flags[k] && (1 > b / (1 + q/100) ^ (effects[n] - 1) ||
      0 == effects[n]) && (use)``: on flag ``k``, while off or decayed below 1x
      (``decayed``).

    Raises:
        FactNotFound: For any other shape.
    """
    shape = f"`{text_of(chain_of(test), source)[:160]}` is not an Auto elixir rule this reads"
    if operator_of(test, source) == "!=":
        chain = chain_of(test)
        if operator_of(chain, source) == "||" and _is_use(unwrapped(field(chain, "right")), source):
            return {"when": "always"}
        raise FactNotFound(shape)
    if test.parent is not None and test.parent.type == "sequence_expression":
        statement = test.parent.parent
        while statement is not None and statement.type != "if_statement":
            statement = statement.parent
        if statement is not None and test.parent.named_children[-1] == test and chain_of(test) == test:
            return _stamina_rule(field(statement, "consequence"), source, shape)
    parts = conjuncts(chain_of(test), source)[1:]
    if not parts or not _is_use(parts[-1], source):
        raise FactNotFound(shape)
    rule: dict[str, Any] = {}
    for part in parts[:-1]:
        effect = _equals_slot(part, source, 0, EFFECTS)
        flag = _equals_slot(part, source, 1, FLAGS)
        if flag is not None and "flag" not in rule:
            rule["flag"] = flag
        elif effect is not None and "flag" in rule:
            rule["not_while_effect"] = effect
        elif effect is not None:
            rule["when"], rule["effect"] = "inactive", effect
        elif "flag" in rule and operator_of(part, source) == "||":
            rule.update(_decay(part, source, shape))
        else:
            raise FactNotFound(shape)
    if "flag" in rule:
        rule.setdefault("when", "flag")
    if "when" not in rule:
        raise FactNotFound(shape)
    return rule


def _stamina_rule(block: Node, source: bytes, shape: str) -> dict[str, Any]:
    """``stamina > f * crew && (use)`` inside the elixir's own ``if``."""
    found = set()
    for node in walk(block):
        if node.type == "binary_expression" and operator_of(node, source) == ">":
            share = unwrapped(field(node, "right"))
            if share.type == "binary_expression" and operator_of(share, source) == "*":
                fraction = literal(field(share, "left"), source)
                if isinstance(fraction, float) and '"StaminaMax"' in text_of(block, source):
                    found.add(fraction)
    if len(found) != 1:
        raise FactNotFound(shape)
    return {"when": "stamina", "fraction": found.pop()}


def _decay(part: Node, source: bytes, shape: str) -> dict[str, Any]:
    """``b`` and ``q`` of ``1 > b / Math.pow(1 + ElixirEffectQTY(q) / 100, effects[n] - 1) || 0 == effects[n]``."""
    below = unwrapped(field(part, "left"))
    off = unwrapped(field(part, "right"))
    effect = _equals_slot(off, source, 0, EFFECTS)
    if below.type != "binary_expression" or literal(field(below, "left"), source) != 1 or effect is None:
        raise FactNotFound(shape)
    ratio = unwrapped(field(below, "right"))
    if ratio.type != "binary_expression" or operator_of(ratio, source) != "/":
        raise FactNotFound(shape)
    base = literal(field(ratio, "left"), source)
    quantity = None
    for call in walk(field(ratio, "right")):
        if call.type == "call_expression" and text_of(field(call, "function"), source).endswith(SPELUNK):
            arguments = field(call, "arguments").named_children
            if arguments and literal(arguments[0], source) == "ElixirEffectQTY":
                quantity = literal(arguments[1], source)
    if isinstance(base, str) or not isinstance(quantity, int):
        raise FactNotFound(shape)
    return {"when": "decayed", "decay_base": base, "decay_quantity": quantity, "effect": effect}


def _flag_sources(cave: Node, source: bytes) -> dict[int, dict[str, Any]]:
    """What raises each flag an elixir rule waits on.

    - raised on every new depth (the ``"q"`` handler), unconditionally:
      ``new_depth``;
    - raised there by ``chance > randomFloat()`` for each of the last depth's
      floor cells: ``new_depth_chance`` with the chance and the loop's cells;
    - raised when a swing fails its ``POW`` roll: ``failed_pow``.

    Raises:
        FactNotFound: If a flag is raised anywhere else.
    """
    sources: dict[int, dict[str, Any]] = {}
    for node in walk(cave):
        if node.type != "assignment_expression":
            continue
        left = text_of(field(node, "left"), source)
        if not left.startswith(FLAGS + "[") or text_of(field(node, "right"), source) != "1":
            continue
        flag = int(literal(field(field(node, "left"), "index"), source))
        sources[flag] = _raised_by(node, source, flag)
    return sources


def _raised_by(raise_: Node, source: bytes, flag: int) -> dict[str, Any]:
    guard = raise_.parent
    while guard is not None and guard.type in ("parenthesized_expression", "sequence_expression"):
        guard = guard.parent
    if (
        guard is not None
        and guard.type == "ternary_expression"
        and '"POW"' in text_of(field(guard, "condition"), source)
    ):
        return {"source": "failed_pow"}
    if not _on_new_depth(raise_, source):
        raise FactNotFound(f"elixir flag {flag} is raised by `{text_of(guard or raise_, source)[:120]}`")
    if guard is not None and guard.type == "binary_expression" and operator_of(guard, source) == "&&":
        for part in conjuncts(guard, source):
            if (
                part.type == "binary_expression"
                and operator_of(part, source) == ">"
                and text_of(field(part, "right"), source).endswith(".randomFloat()")
            ):
                chance = literal(field(part, "left"), source)
                return {"source": "new_depth_chance", "chance": chance, "cells": _loop_cells(guard, source)}
        raise FactNotFound(f"elixir flag {flag} is raised under `{text_of(guard, source)[:120]}`")
    return {"source": "new_depth"}


def _on_new_depth(node: Node, source: bytes) -> bool:
    """Whether ``node`` runs in the ``"q"`` handler, which lays out a new depth."""
    current = node
    while current.parent is not None:
        parent = current.parent
        if (
            parent.type == "if_statement"
            and current == parent.child_by_field_name("consequence")
            and '"q"' in text_of(field(parent, "condition"), source)
        ):
            return True
        current = parent
    return False


def _loop_cells(node: Node, source: bytes) -> int:
    """``n`` of the ``for (...; n > i;)`` around ``node``."""
    current = node.parent
    while current is not None and current.type != "for_statement":
        current = current.parent
    test = loop_test(current) if current is not None else None
    cells = literal(field(test, "left"), source) if test is not None and test.type == "binary_expression" else None
    if not isinstance(cells, int):
        raise FactNotFound("a flag's chance is not taken once per cell")
    return cells


def _with_source(rule: dict[str, Any], flags: dict[int, dict[str, Any]]) -> dict[str, Any]:
    """The rule with the flag it waits on replaced by what raises that flag."""
    if "flag" not in rule:
        return rule
    flag = rule.pop("flag")
    if flag not in flags:
        raise FactNotFound(f"elixir {rule['elixir']} waits on flag {flag}, which nothing raises")
    return {**rule, **flags[flag]}


def _is_use(node: Node, source: bytes) -> bool:
    """Whether ``node`` is ``(this._DN1 = 1)``, alone or after clearing a flag."""
    node = unwrapped(node)
    last = unwrapped(node.named_children[-1]) if node.type == "sequence_expression" else node
    return last.type == "assignment_expression" and text_of(field(last, "right"), source) == "1" and text_of(
        field(last, "left"), source
    ) == "this._DN1"


def _equals_slot(node: Node, source: bytes, value: int, of: str) -> int | None:
    """``n`` where ``node`` is ``value == of[n]``, otherwise None."""
    node = unwrapped(node)
    if node.type != "binary_expression" or operator_of(node, source) != "==":
        return None
    left, right = unwrapped(field(node, "left")), bare(field(node, "right"))
    if left.type != "number" or literal(left, source) != value or right.type != "subscript_expression":
        return None
    if text_of(field(right, "object"), source) != of:
        return None
    index = literal(field(right, "index"), source)
    return index if isinstance(index, int) else None
