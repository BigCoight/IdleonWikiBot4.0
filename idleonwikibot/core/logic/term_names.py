"""The minifier-proof name of each term a rule's code reads, and what is worked out once per parsed node.

A name leaves out what the minifier renames on every build: :mod:`core.logic.run_rule` lists each form.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import NamedTuple

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.evaluate_values import parse_number, unescape
from idleonwikibot.core.extract.save_keys import GAME_ATTRIBUTE
from idleonwikibot.core.logic.rule_math import CONVERSIONS, number_text

#: Engine calls whose receiver is a game attribute's name.
ATTRIBUTE_CALLS = (GAME_ATTRIBUTE,)

#: The engine call that reads a server variable.
SERVER_CALL = "getServerVarLoad"

#: The engine's random draws. Named ``random.<method>(<arguments>)`` whatever
#: the receiver, so a caller binds the draw a table is taken at.
RANDOM_CALLS = ("randomFloat", "randomInt", "randomFloatBetween")

#: The prefix of the game's logic blocks.
BLOCK = "_customBlock_"

#: The longest name the minifier gives a module: a call on one is named
#: ``engine.<method>(...)``, whatever the module is called in this build.
MODULE_ALIAS = 2


#: ``Block('key', number, ...)``: a block called for one row, as the bonus flow writes the term.
CALL_TERM = re.compile(r"^(?P<block>\w+)\('(?P<key>[^']*)', (?P<number>\d+)")


class CalledRow(NamedTuple):
    """A block's branch called for one row: ``Minehead('UpgradeQTY', 3, 0)`` is ``Minehead``, ``UpgradeQTY``, 3."""

    block: str
    key: str
    number: int


def called_row(term: str) -> CalledRow | None:
    """The row ``term`` calls a block's branch for, or None where it is no such call."""
    found = CALL_TERM.match(term)
    return None if found is None else CalledRow(str(found["block"]), str(found["key"]), int(str(found["number"])))


def _unquoted(node: Node) -> str | None:
    """The value of a string literal, or None."""
    if node.type != "string":
        return None
    return unescape(nodes.own_text(node)[1:-1])


def term_name(node: Node) -> str | None:
    """The minifier-proof name of the term ``node`` reads, or None.

    None where the node is not a term at all -- arithmetic, a literal -- or
    names something through a local the rule did not declare as an input.
    """
    if node.type == "parenthesized_expression" and node.named_children:
        return term_name(node.named_children[0])
    if node.type in {"identifier", "this"}:
        return nodes.own_text(node)
    if node.type == "member_expression":
        return _member_name(node)
    if node.type == "subscript_expression":
        target, index = node.child_by_field_name("object"), node.child_by_field_name("index")
        if target is None or index is None:
            return None
        owner = term_name(target)
        return f"{owner}[{_argument(index)}]" if owner is not None else None
    if node.type == "call_expression":
        return _call_name(node)
    return None


def _member_name(node: Node) -> str | None:
    target, prop = node.child_by_field_name("object"), node.child_by_field_name("property")
    if target is None or prop is None:
        return None
    name = nodes.own_text(prop)
    # `a.engine.gameAttributes.h.Dream` is the attribute `Dream`.
    if target.type == "member_expression" and nodes.own_text(target).endswith("gameAttributes.h"):
        return name
    if target.type == "this":
        return f"this.{name}"
    owner = term_name(target)
    return f"{owner}.{name}" if owner is not None else None


def _call_name(node: Node) -> str | None:
    callee, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
    if callee is None or arguments is None or callee.type != "member_expression":
        return None
    method = nodes.own_text(callee.child_by_field_name("property") or callee)
    args = arguments.named_children
    if method in CONVERSIONS or method == "__cast":
        return term_name(args[0]) if args else None
    if method in ATTRIBUTE_CALLS and len(args) == 1:
        return _unquoted(args[0])
    if method == SERVER_CALL and len(args) == 1:
        found = _unquoted(args[0])
        return f"server.{found}" if found is not None else None
    listed = ",".join(_argument(one) for one in args)
    if method in RANDOM_CALLS:
        return f"random.{method}({listed})"
    if method.startswith(BLOCK):
        return f"{method[len(BLOCK):]}({listed})"
    receiver = callee.child_by_field_name("object")
    if receiver is not None and receiver.type == "identifier" and len(nodes.own_text(receiver)) <= MODULE_ALIAS:
        # `u.getTotalBoxesOpened()`: a module the minifier named, renamed next build.
        return f"engine.{method}({listed})"
    owner = term_name(receiver) if receiver is not None else None
    return f"{owner}.{method}({listed})" if owner is not None else None


def _argument(node: Node) -> str:
    """One argument or index as a name writes it: literals as the game wrote them."""
    if node.type == "number":
        return number_text(parse_number(nodes.own_text(node)))
    if node.type == "binary_expression" and nodes.own_text(node).startswith("0|"):
        right = node.child_by_field_name("right")
        if right is not None:
            return _argument(right)
    named = term_name(node)
    return named if named is not None else nodes.own_text(node)


@dataclass(slots=True)
class NodeNotes:
    """What the code says at each node, by the node's id: a rule run once per level reads the same nodes each time.

    An id is a node's own only while its tree is held, so one of these goes with trees that outlive it:
    :data:`core.logic.run_rule.KEPT` with the expressions parsed once, a fresh one with any other tree.
    """

    names: dict[int, str | None] = field(default_factory=dict[int, str | None])
    numbers: dict[int, int | float] = field(default_factory=dict[int, int | float])
    texts: dict[int, str] = field(default_factory=dict[int, str])

    def name(self, node: Node) -> str | None:
        """:func:`term_name` of ``node``."""
        at = node.id
        if at not in self.names:
            self.names[at] = term_name(node)
        return self.names[at]

    def number(self, node: Node) -> int | float:
        """The number ``node`` writes."""
        at = node.id
        if at not in self.numbers:
            self.numbers[at] = parse_number(nodes.own_text(node))
        return self.numbers[at]

    def text(self, node: Node) -> str:
        """``node``'s own text."""
        at = node.id
        if at not in self.texts:
            self.texts[at] = nodes.own_text(node)
        return self.texts[at]
