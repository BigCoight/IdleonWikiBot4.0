"""Where a shape looks: the code around something the minifier never renames.

A shape is anchored on a string literal (``"CogSm"``, a save key, a behaviour's
name) or on a name the compiler keeps (``_customBlock_ResearchStuff``). Its
scope is **the innermost function holding each occurrence**, so a pattern is
matched against a few thousand nodes rather than the bundle's ten million, and
its pieces are the code near the anchor.

An occurrence is found by its bytes and confirmed by the syntax tree: the
node at those bytes must be a string literal of exactly that value, or a name
of exactly that spelling. A comment or a longer string that happens to hold
the text is not an occurrence.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.facts import FactNotFound, Memo
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, canonical
from idleonwikibot.core.logic.canonical import unquoted as string_value
from idleonwikibot.facts.shapes.holes import HoleType
from idleonwikibot.facts.shapes.links import read_on

#: Node types that are a function's whole body.
FUNCTIONS = frozenset({
    "function_expression", "function_declaration", "arrow_function",
    "method_definition", "function",
})  # fmt: skip


#: The largest function an anchor's scope may be, in bytes. The game's largest
#: handlers are a few hundred kilobytes; the bundle's wrapper is fifteen million.
LARGEST = 2_000_000


@dataclass(frozen=True, slots=True)
class Literal:
    """A string literal in the code, by its value."""

    value: str

    def needles(self) -> tuple[bytes, ...]:
        quoted = json.dumps(self.value, ensure_ascii=False).encode()
        return quoted, f"'{self.value}'".encode()

    def holds(self, node: Node) -> bool:
        raw = node.text
        return node.type == "string" and raw is not None and string_value(raw.decode()) == self.value


@dataclass(frozen=True, slots=True)
class Name:
    """A name the compiler keeps: a block (``_customBlock_X``), a property. With ``called``, each
    call of that name is its own scope (``min(...)``), rather than the function holding it: for
    code read wherever the bundle calls it, which would otherwise be most of the bundle."""

    name: str
    called: bool = False

    def needles(self) -> tuple[bytes, ...]:
        return (self.name.encode(),)

    def holds(self, node: Node) -> bool:
        return node.type in {"identifier", "property_identifier"} and node.text == self.name.encode()


@dataclass(frozen=True, slots=True)
class Prefix:
    """A string literal in the code that starts with ``value``: a text whose
    end the game rewords from build to build."""

    value: str

    def needles(self) -> tuple[bytes, ...]:
        return f'"{self.value}'.encode(), f"'{self.value}".encode()

    def holds(self, node: Node) -> bool:
        raw = node.text
        return node.type == "string" and raw is not None and string_value(raw.decode()).startswith(self.value)

    def holds_value(self, value: Json) -> bool:
        return isinstance(value, str) and value.startswith(self.value)


@dataclass(frozen=True, slots=True)
class Indexed:
    """A name read at one index, as the code writes it: ``HolesInfo[62]``, a
    list's one entry the screen reads."""

    name: str
    index: str

    def needles(self) -> tuple[bytes, ...]:
        return (self.name.encode(),)

    def holds(self, node: Node) -> bool:
        read = node.parent
        subscript = read.parent if read is not None else None
        index = subscript.child_by_field_name("index") if subscript is not None else None
        return (Name(self.name).holds(node) and subscript is not None and subscript.type == "subscript_expression"
                and subscript.child_by_field_name("object") == read and index is not None
                and index.text == self.index.encode())


#: What a shape is anchored on.
type Anchor = Literal | Name | Prefix | Indexed


@dataclass(frozen=True, slots=True)
class Screen:
    """A behaviour, by what its code names: every behaviour class whose methods
    hold each of ``holds``. Its scope is the whole prototype, for a screen that
    builds a value in one method and uses it in another; its pieces say which
    of the behaviours found is the one. ``named`` is the behaviour's own name,
    as the bundle declares it (``scripts.ActorEvents_38``).
    """

    holds: tuple[Anchor, ...] = ()
    named: str | None = None


def screen_prototypes(root: Node, source: bytes, screen: Screen) -> list[Node]:
    """Each behaviour prototype ``screen`` names, in the code's order."""
    # Imported here: the behaviours are read from the bundle's whole tree.
    from idleonwikibot.core.extract.code_literals import behaviour_prototypes

    found = [
        methods for name, methods in behaviour_prototypes(root, source).items()
        if screen.named in {None, name} and all(occurrences(methods, source, anchor) for anchor in screen.holds)
    ]
    return sorted(found, key=lambda one: one.start_byte)


def screens(root: Node, source: bytes, screen: Screen) -> list[Canon]:
    """The canonical tree of each behaviour prototype ``screen`` names."""
    return [canonical_of(one) for one in screen_prototypes(root, source, screen)]


def one_screen(root: Node, source: bytes, screen: Screen) -> Node:
    """The one behaviour prototype ``screen`` names.

    Raises:
        FactNotFound: If it names other than one behaviour.
    """
    found = screen_prototypes(root, source, screen)
    if len(found) != 1:
        raise FactNotFound(f"{screen} matched {len(found)} behaviours, wanted 1")
    return found[0]


def anchors_in(reader: object) -> list[Anchor]:
    """Every anchor a reader names, however deeply its shapes nest it."""
    found: list[Anchor] = []
    seen: set[int] = set()

    def walk(one: object) -> None:
        if id(one) in seen or isinstance(one, (str, bytes, int, float, bool)) or one is None:
            return
        seen.add(id(one))
        if isinstance(one, (Literal, Name, Prefix)):
            found.append(one)
            return
        if isinstance(one, dict):
            for value in one.values():
                walk(value)
        elif isinstance(one, (list, tuple, set, frozenset)):
            for value in one:
                walk(value)
        elif hasattr(one, "__dataclass_fields__"):
            for name in one.__dataclass_fields__:
                walk(getattr(one, name, None))

    walk(reader)
    return found


def occurrences(within: Node, source: bytes, anchor: Anchor) -> list[Node]:
    """Every node under ``within`` that is ``anchor``, in the code's order."""
    found: list[Node] = []
    for needle in anchor.needles():
        at = source.find(needle, within.start_byte, within.end_byte)
        while at != -1:
            node = within.descendant_for_byte_range(at, at + len(needle))
            if node is not None and node.start_byte == at and anchor.holds(node):
                found.append(node)
            at = source.find(needle, at + 1, within.end_byte)
    return sorted(found, key=lambda one: one.start_byte)


def scope_of(node: Node, within: Node) -> Node:
    """The innermost function holding ``node`` -- for a method's name, the
    method -- or ``within`` where that is smaller or there is none."""
    current: Node | None = node
    while current is not None and current != within:
        if current.type in FUNCTIONS:
            return current
        value = current.child_by_field_name("value") if current.type == "pair" else None
        if value is not None and value.type in FUNCTIONS:
            return value
        current = current.parent
    return within


def _scope(node: Node, within: Node, anchor: Anchor) -> Node | None:
    """The scope of one occurrence: the call it names where ``anchor`` is read ``called`` (None
    where it is no call's name), else the function holding it."""
    if not isinstance(anchor, Name) or not anchor.called:
        return scope_of(node, within)
    named = node.parent if node.parent is not None and node.parent.type == "member_expression" else node
    call = named.parent
    return call if call is not None and call.type == "call_expression" and call.child_by_field_name("function") == named else None


def around(node: Node, limit: int) -> Node:
    """The largest expression holding ``node`` -- ``node`` itself at least -- no
    longer than ``limit`` bytes, without leaving the statement or function it is in."""
    best = node
    current = node.parent
    while current is not None and current.type not in FUNCTIONS and not current.type.endswith(("statement", "declaration")):
        if current.end_byte - current.start_byte > limit:
            break
        if current.type.endswith("expression"):
            best = current
        current = current.parent
    return best


def scopes(within: Node, source: bytes, anchor: Anchor | None) -> list[Canon]:
    """The canonical tree of each scope ``anchor`` has under ``within``, each once,
    a scope inside another read as part of it.

    No anchor is ``within`` itself: a fact already pointed at its block or branch.
    An occurrence in no function smaller than :data:`LARGEST` gives no scope.
    """
    nodes = [within] if anchor is None else [
        scope for one in occurrences(within, source, anchor) if (scope := _scope(one, within, anchor)) is not None]
    if anchor is not None:
        # The bundle's own wrapper holds every statement outside a function;
        # built whole it is ten million nodes, and no piece is near it.
        nodes = [one for one in nodes if one.end_byte - one.start_byte <= LARGEST]
    unique = {(one.start_byte, one.end_byte): one for one in nodes}
    # A scope inside another is read with it: kept, its code would be matched twice.
    outer = [
        span for span in unique
        if not any(other != span and other[0] <= span[0] and span[1] <= other[1] for other in unique)
    ]
    return [canonical_of(unique[span]) for span in sorted(outer)]


#: Each node's canonical tree, by its span.
_CANONS: Memo[Canon] = Memo()


def canonical_of(node: Node) -> Canon:
    """``node``'s canonical tree, built once per facts pass."""
    return _CANONS.remembered(("canonical", node.start_byte, node.end_byte), lambda: canonical(node))


def read_wanted(wanted: tuple[str, Mapping[str, HoleType]], node: Node | Canon) -> dict[str, Json] | None:
    """The holes of a ``(pattern, holes)`` pair read on ``node``'s canonical tree, or None."""
    return read_on(wanted[0], node if isinstance(node, Canon) else canonical_of(node), wanted[1])
