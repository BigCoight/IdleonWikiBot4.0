"""Holes that read a chain of conditionals arm by arm.

A screen that pays by tiers writes them as one chain, ``a ? pay1 : b ? pay2 :
pay3`` or ``if (a) {...} else if (b) {...} else {...}``. :class:`Tiers` reads
the chain at its top: each arm's test and what it runs, the last arm, run when
no test holds, with no test. :class:`ChainOf` finds the chain from code inside
one of its arms, through the ``else`` arms above it, so a fact anchors on what
an arm does and reads the whole chain.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon
from idleonwikibot.facts.shapes.holes import HoleRefused, HoleType
from idleonwikibot.facts.shapes.inside import Around, read_hole
from idleonwikibot.facts.shapes.values import table

#: Kinds of conditional a chain is written with.
CONDITIONALS = frozenset({"ternary", "if"})
#: What sits between an arm's test and the code it runs: a sequence the minifier
#: folded them into, a block, a statement, brackets.
WRAPPERS = frozenset({"sequence_expression", "parenthesized_expression", "expression_statement", "statement_block"})


def _arm(node: Canon | None) -> Canon | None:
    """An arm's code: a block of one statement is that statement; an empty one is none."""
    while node is not None and node.kind == "block" and len(node.children) == 1:
        node = node.children[0]
    return None if node is None or node.kind in {"empty", "block"} and not node.children else node


@dataclass(frozen=True, slots=True)
class Tiers(Around):
    """A chain of conditionals, each arm read as ``{"test": <test read>, **<arm
    read>}``, the last arm's test None: ``test`` reads an arm's test, ``arm``
    the code it runs, as a mapping."""

    test: HoleType
    arm: HoleType

    def read_in(self, node: Canon, source: bytes, root: Node) -> list[Json]:
        tiers: list[Json] = []
        current: Canon | None = node
        while current is not None and current.kind in CONDITIONALS:
            condition, then, otherwise = current.children
            tiers.append({"test": read_hole(self.test, condition, source, root),
                          **table(read_hole(self.arm, then, source, root))})
            current = _arm(otherwise)
        if current is not None and tiers:
            tiers.append({"test": None, **table(read_hole(self.arm, current, source, root))})
        return tiers

    def describe(self) -> str:
        return "each arm of a chain of conditionals"


def _arm_of(node: Node) -> Node | None:
    """The conditional whose arm holds ``node`` directly, through its wrappers."""
    while node.parent is not None and (node.parent.type in WRAPPERS or (
            node.parent.type == "for_statement" and node.parent.child_by_field_name("initializer") == node)):
        node = node.parent
    parent = node.parent
    if parent is not None and parent.type == "else_clause":
        return parent.parent if parent.parent is not None and parent.parent.type == "if_statement" else None
    if parent is not None and parent.type in {"ternary_expression", "if_statement"} and node in (
            parent.child_by_field_name("consequence"), parent.child_by_field_name("alternative")):
        return parent
    return None


def _top(arm: Node) -> Node:
    """The first test of the chain ``arm`` is in: up through each ``else``."""
    top = arm
    while top.parent is not None:
        parent = top.parent
        if parent.type == "ternary_expression" and parent.child_by_field_name("alternative") == top:
            top = parent
            continue
        holder = parent.parent if parent.type in {"expression_statement", "parenthesized_expression"} else parent
        if holder is not None and holder.type == "else_clause" and holder.parent is not None \
                and holder.parent.type == "if_statement":
            top = holder.parent
            continue
        break
    return top


@dataclass(frozen=True, slots=True)
class ChainOf(Around):
    """The chain of conditionals whose arm holds this code, read from its top by
    ``tiers``; code in no arm refuses."""

    tiers: Tiers

    def read_in(self, node: Canon, source: bytes, root: Node) -> Json:
        # Imported here: the anchors read holes, which read this module's neighbours.
        from idleonwikibot.facts.shapes.anchors import canonical_of

        at = root.descendant_for_byte_range(node.start, node.end)
        arm = _arm_of(at) if at is not None else None
        if arm is None:
            raise HoleRefused("the code is in no arm of a conditional")
        top = _top(arm)
        return {"at": top.start_byte, "tiers": self.tiers.read_in(canonical_of(top), source, root)}

    def describe(self) -> str:
        return "the chain of conditionals it is an arm of"
