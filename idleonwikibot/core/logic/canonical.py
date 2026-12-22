"""The game's code as a canonical tree: one spelling for one meaning.

A fact read by matching the code has to survive a rebuild, and a rebuild
changes the spelling of the code while keeping its meaning: the minifier renames
``c.randomFloat()`` to ``u.randomFloat()``, writes ``P<5`` where it wrote
``5>P``, and parks a value in a temporary it read on the next line. This tree
takes those differences out, so a pattern written once (:mod:`facts.shapes`)
matches every spelling of the same code:

- **minified aliases are resolved**, in the rule runner's names
  (:func:`core.logic.term_names.term_name`): ``a.engine.getGameAttribute("X")``
  and ``a.engine.gameAttributes.h.X`` are ``X``; ``m._customBlock_F(..)`` is
  ``F(..)``; ``Math.floor(..)`` is ``floor(..)``; a random draw is
  ``random.randomFloat()`` whatever its receiver; a call on a module the
  minifier named is ``engine.m(..)``; ``c.asNumber(x)``, ``h.string(x)`` and
  ``0|x`` and ``x|0`` are ``x``;
- **a comparison faces one way**: ``P<5`` is ``5>P`` and ``P<=5`` is ``5>=P``;
  the sides of ``==`` and ``!=`` are sorted;
- **``*`` is flattened and its operands sorted; ``+`` is too, unless an
  operand is a string** -- ``+`` is also concatenation, where order is the
  meaning, and a sum on a concatenation's right stays a group; ``&&`` and
  ``||`` are flattened and keep their order;
- **parentheses and temporaries are gone**: an alias of the engine or of a
  table (``s=a.engine``, ``e=CL.NinjaInfo[13]``) is replaced by what it names,
  and a value assigned to a local and read once, in the next statement, is
  moved into that read.

**Every node keeps the byte span of the code it came from**, so a node found by
a pattern, or clicked in the capture view, is a place in the bundle.

The tree is built for one function or expression at a time, never for the
whole bundle: ten million nodes do not fit in Python objects at any useful
speed, and every caller starts from an anchor that locates its code first.
"""

from __future__ import annotations

import hashlib
import json
import sys
from collections.abc import Iterator, Sequence
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.evaluate_values import parse_number, unescape

#: The operators whose operands are one list rather than a nested pair.
FLATTENED = frozenset({"+", "*", "&&", "||"})

#: The comparisons that are turned to face the other way.
FLIPPED = {"<": ">", "<=": ">="}

#: The comparisons whose two sides are sorted.
SYMMETRIC = frozenset({"==", "!=", "===", "!=="})

#: Engine calls that convert their one argument and are otherwise transparent.
CONVERSIONS = frozenset({"asNumber", "string", "__cast"})

#: The engine's random draws.
RANDOM_CALLS = frozenset({"randomFloat", "randomInt", "randomFloatBetween"})

#: The prefix of the game's logic blocks.
BLOCK = "_customBlock_"

#: The recursion limit the passes need: a long ternary chain nests an arm deep.
DEPTH = 20_000

#: The longest name the minifier gives a module.
MODULE_ALIAS = 2

#: Kinds a node can have. ``attr`` is a game attribute resolved from the
#: engine; ``name`` is an identifier as written (a local, a parameter, a
#: module).
KINDS = frozenset({
    "num", "str", "lit", "name", "attr", "member", "index", "call", "method",
    "binary", "unary", "update", "assign", "ternary", "seq", "array", "object",
    "pair", "block", "if", "for", "forin", "while", "return", "jump",
    "function", "new", "empty", "other",
})  # fmt: skip


@dataclass(frozen=True, slots=True)
class Canon:
    """One node of the canonical tree."""

    kind: str
    #: The operator, the name, the called function or method, or a literal's
    #: canonical text.
    label: str
    children: tuple[Canon, ...]
    #: The byte span of the code this node stands for.
    start: int
    end: int
    #: A number's or a string's value.
    value: float | str | None
    #: Equal for two nodes exactly when they are the same canonical code.
    digest: bytes

    def walk(self) -> Iterator[Canon]:
        """This node and every node under it, parents first."""
        stack = [self]
        while stack:
            one = stack.pop()
            yield one
            stack.extend(reversed(one.children))

    @property
    def sort_key(self) -> tuple[str, str, bytes]:
        return (self.kind, self.label, self.digest)


def make(
    kind: str,
    label: str,
    children: Sequence[Canon] = (),
    start: int = 0,
    end: int = 0,
    value: float | str | None = None,
) -> Canon:
    """A node, with the aliases it spells resolved and its operands in order."""
    resolved = _resolved(kind, label, tuple(children), start, end, value)
    if resolved is not None:
        return resolved
    kind, label, children = _ordered(kind, label, tuple(children))
    return _node(kind, label, children, start, end, value)


def _node(
    kind: str,
    label: str,
    children: tuple[Canon, ...],
    start: int,
    end: int,
    value: float | str | None,
) -> Canon:
    digest = hashlib.blake2b(digest_size=12)
    digest.update(f"{kind}\0{label}\0".encode())
    for child in children:
        digest.update(child.digest)
    return Canon(kind, label, children, start, end, value, digest.digest())


def number(value: float, start: int = 0, end: int = 0) -> Canon:
    """A number, labelled as the game would print it: ``5``, not ``5.0``."""
    as_float = float(value)
    label = str(int(as_float)) if as_float.is_integer() and abs(as_float) < 1e16 else repr(as_float)
    return _node("num", label, (), start, end, as_float)


def string(value: str, start: int = 0, end: int = 0) -> Canon:
    return _node("str", json.dumps(value, ensure_ascii=False), (), start, end, value)


def _resolved(
    kind: str,
    label: str,
    children: tuple[Canon, ...],
    start: int,
    end: int,
    value: float | str | None,
) -> Canon | None:
    """The node an alias spells, or None where this node is not one."""
    if kind == "member":
        return _resolved_member(children[0], label, start, end)
    if kind == "method":
        return _resolved_method(children[0], label, children[1:], start, end)
    if kind == "binary" and label == "|" and _is_number(children[0], 0):
        # `0|x`: the compiler's integer cast of an index.
        return spanning(children[1], start, end)
    if kind == "binary" and label == "|" and _is_number(children[1], 0):
        return spanning(children[0], start, end)
    if kind == "unary" and label == "-" and children[0].kind == "num":
        assert isinstance(children[0].value, float)
        return number(-children[0].value, start, end)
    if kind == "unary" and label == "void":
        return _node("lit", "undefined", (), start, end, None)
    return None


def _resolved_member(owner: Canon, prop: str, start: int, end: int) -> Canon | None:
    if prop == "engine":
        return _node("name", "engine", (), start, end, None)
    if prop == "h" and owner.kind == "member" and owner.label == "gameAttributes":
        return _node("name", "attributes", (), start, end, None)
    if owner.kind == "name" and owner.label == "attributes":
        return _node("attr", prop, (), start, end, None)
    if owner.kind == "name" and owner.label == "server":
        # A pattern writes a server variable as the rule runner names it.
        return _node("attr", f"server.{prop}", (), start, end, None)
    return None


def _resolved_method(
    receiver: Canon, method: str, arguments: tuple[Canon, ...], start: int, end: int
) -> Canon | None:
    if method.startswith(BLOCK):
        return make("call", method[len(BLOCK) :], arguments, start, end)
    if receiver.kind == "name" and receiver.label == "Math":
        return make("call", method, arguments, start, end)
    if method in CONVERSIONS and arguments:
        return spanning(arguments[0], start, end)
    one_string = len(arguments) == 1 and arguments[0].kind == "str"
    if method == "getGameAttribute" and one_string:
        return _node("attr", str(arguments[0].value), (), start, end, None)
    if method == "getServerVarLoad" and one_string:
        return _node("attr", f"server.{arguments[0].value}", (), start, end, None)
    if method in RANDOM_CALLS and not (receiver.kind == "name" and receiver.label == "random"):
        named = _node("name", "random", (), receiver.start, receiver.end, None)
        return make("method", method, (named, *arguments), start, end)
    return None


def _ordered(kind: str, label: str, children: tuple[Canon, ...]) -> tuple[str, str, tuple[Canon, ...]]:
    """Comparisons turned one way, and the operands of ``+ * && ||`` flattened
    and, where order does not matter, sorted."""
    if kind != "binary":
        return kind, label, children
    if label in FLIPPED:
        return kind, FLIPPED[label], (children[1], children[0])
    if label in SYMMETRIC:
        return kind, label, tuple(sorted(children, key=lambda one: one.sort_key))
    if label not in FLATTENED:
        return kind, label, children
    # A concatenation's right operand is grouped: `"" + (400 + x)` is "" and a
    # number, while `"" + 400 + x` is three pieces of text.
    concatenation = label == "+" and stringy(children)
    flat: list[Canon] = []
    for position, child in enumerate(children):
        merged = child.kind == "binary" and child.label == label and (position == 0 or not concatenation)
        flat.extend(child.children if merged else (child,))
    # A pattern's hole may stand for a string, so a sum holding one keeps its
    # written order; matching follows the code, which sorts a numeric sum.
    holed = any(one.kind == "name" and one.label.startswith("$") for one in flat)
    if label == "*" or (label == "+" and not stringy(flat) and not holed):
        flat.sort(key=lambda one: one.sort_key)
    return kind, label, tuple(flat)


def stringy(operands: Sequence[Canon]) -> bool:
    """Whether a sum is a concatenation: one operand is a string, or is one."""
    return any(
        one.kind == "str" or (one.kind == "binary" and one.label == "+" and stringy(one.children))
        for one in operands
    )


def spanning(node: Canon, start: int, end: int) -> Canon:
    """``node`` standing for the wider code ``start..end`` that wraps it."""
    return Canon(node.kind, node.label, node.children, start, end, node.value, node.digest)


def _is_number(node: Canon, value: float) -> bool:
    return node.kind == "num" and node.value == value


def canonical(node: Node) -> Canon:
    """The canonical tree of ``node``: built, temporaries removed, modules named.

    ``node`` is a function, a statement or an expression of a parsed bundle;
    its spans are the bundle's.
    """
    # Imported here: the passes import this module's constructors.
    from idleonwikibot.core.logic.canonical_build import build
    from idleonwikibot.core.logic.canonical_tidy import modules_named, tidied

    # Every pass recurses once per level, and a long ternary chain is a level
    # per arm.
    sys.setrecursionlimit(max(sys.getrecursionlimit(), DEPTH))
    return modules_named(tidied(build(node)))


def text(node: Canon) -> str:
    """The node as canonical code, operands in canonical order."""
    from idleonwikibot.core.logic.canonical_render import canonical_text

    return canonical_text(node)


def number_value(node: Canon) -> float:
    """A number node's value.

    Raises:
        TypeError: If the node is not a number.
    """
    if node.kind != "num" or not isinstance(node.value, float):
        raise TypeError(f"{node.kind} {node.label!r} is not a number")
    return node.value


def unquoted(raw: str) -> str:
    """A JavaScript string literal's value, quotes included in ``raw``."""
    return unescape(raw[1:-1])


def parsed_number(raw: str) -> float:
    return float(parse_number(raw))


def and_parts(test: Canon) -> list[Canon]:
    """A test's value's parts, each part of an ``&&`` on its own."""
    if test.kind == "seq" and test.children:
        test = test.children[-1]
    if test.kind == "binary" and test.label == "&&":
        return [part for one in test.children for part in and_parts(one)]
    return [test]
