"""The scenes shapes: what each scene behaviour's own code does, read act by act.

A scene behaviour's body (:func:`core.extract.scene_code.common._scene_bodies`)
is read as its calls and assignments in order (:func:`acts_in_order`).

- :class:`SceneWords` gives, per scene, the words its acts name in order, each
  once: an assignment of a word to a field (``x.dummyMonsterTYPE = "frog"``) or
  a call given a word first (``CreateMonster("frog", ...)``).
- :class:`MapDrops` gives, per map, the monsters code outside the scenes
  calls up where a ``N == CurrentMap`` test guards the call (an ``if``,
  ``&&`` or conditional on the way to it);
- :class:`ScenePortals` gives each scene's exits -- the numbers pushed onto
  ``this._dummyList`` since it was emptied, before it is pushed onto the
  scene's ``_PortalsXY`` -- and the portals it makes: an actor of the portal
  type at a place, with the ``dummyActor`` pushed before it.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import cast

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.code_literals import (
    literal,
    matched_quietly,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import FactNotFound, Memo, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.scene_code.common import _scene_bodies
from idleonwikibot.core.logic.canonical import and_parts
from idleonwikibot.facts.shapes.anchors import canonical_of
from idleonwikibot.facts.shapes.collect import guarded_by
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.links import read_on


class _Tree:
    def __init__(self, root: Node) -> None:
        self.root_node = root


def scene_nodes(root: Node) -> list[tuple[int, Node]]:
    """Each scene behaviour's body, by its scene id."""
    found = []
    for scene, start, end in _scene_bodies(cast(Tree, _Tree(root))):
        node = root.descendant_for_byte_range(start, end)
        if node is not None:
            found.append((scene, node))
    return found



#: The only nodes a scene's readers act on.
ACTS = "[(call_expression) (assignment_expression)] @act"


#: Each node's calls and assignments in order, by its span.
_ACTS: Memo[list[Node]] = Memo()


def acts_in_order(node: Node) -> list[Node]:
    """Every call and assignment under ``node``, in the order :func:`~idleonwikibot.core.extract.nodes.walk`
    meets them (an enclosing one first), found by a query and kept for the pass."""
    return _ACTS.remembered(
        ("acts", node.start_byte, node.end_byte),
        lambda: sorted(
            (one["act"] for one in matched_quietly(node, ACTS)),
            key=lambda one: (one.start_byte, -one.end_byte),
        ),
    )


def property_of(node: Node, source: bytes) -> str:
    """The property a member expression names, or ``""``."""
    named = node.child_by_field_name("property") if node.type == "member_expression" else None
    return text_of(named, source) if named is not None else ""


def called(node: Node, source: bytes) -> tuple[str, list[Node]]:
    """A call's method name and its arguments, or ``("", [])`` for anything else."""
    if node.type != "call_expression":
        return "", []
    function = node.child_by_field_name("function")
    arguments = node.child_by_field_name("arguments")
    name = property_of(function, source) if function is not None else ""
    return name, list(arguments.named_children) if arguments is not None else []


def _word(value: Json) -> str | None:
    """A literal that is one word, as the game names a monster or a picture."""
    return value if isinstance(value, str) and value and value.replace("_", "").isalnum() else None


def _named(node: Node, source: bytes, kind: str, name: str) -> str | None:
    """The word an act names: ``<x>.<name> = "<word>"`` (``assign``) or
    ``<x>.<name>("<word>", ...)`` (``call``)."""
    if kind == "assign":
        if node.type != "assignment_expression":
            return None
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is None or right is None or right.type != "string" or property_of(left, source) != name:
            return None
        return _word(literal(right, source))
    method, arguments = called(node, source)
    if method != name or not arguments or arguments[0].type != "string":
        return None
    return _word(literal(arguments[0], source))


@dataclass(frozen=True, eq=False)
class SceneWords:
    """``{"scenes": {scene: [word, ...]}}``: per scene, the words its acts
    name by the first of ``named`` (``(kind, name)``, ``kind`` ``assign`` or
    ``call``) that reads each act, in order, each once. Compared and hashed as
    itself.

    Raises:
        FactNotFound: If no scene names one.
    """

    named: tuple[tuple[str, str], ...]

    def __call__(self, node: Node, source: bytes) -> Record:
        scenes: dict[str, Json] = {}
        for scene, body in scene_nodes(node):
            words = [
                word for act in acts_in_order(body)
                if (word := next((one for kind, name in self.named if (one := _named(act, source, kind, name))), None))
            ]
            if words:
                scenes[str(scene)] = list(dict.fromkeys(words))
        if not scenes:
            raise FactNotFound(f"no scene behaviour names a word by {', '.join(name for _kind, name in self.named)}")
        return {"scenes": scenes}


@dataclass(frozen=True, eq=False)
class ScenePortals:
    """``{"scenes": {scene: {"exits", "portals"}}}``, every scene listing one;
    a portal is an actor of type ``portal_type``. Compared and hashed as itself.

    Raises:
        FactNotFound: If no scene lists an exit.
    """

    portal_type: int

    def __call__(self, node: Node, source: bytes) -> Record:
        return _portals(node, source, self.portal_type)


def _number(node: Node, source: bytes) -> float | None:
    try:
        return float(text_of(node, source))
    except ValueError:
        return None


def _elements(node: Node) -> list[Node]:
    """The comma sequence ``node`` is an element of, flattened, or ``node`` alone."""
    top = node
    while top.parent is not None and top.parent.type in {"sequence_expression", "parenthesized_expression"}:
        top = top.parent
    out: list[Node] = []

    def flat(one: Node) -> None:
        one = unwrapped(one)
        if one.type == "sequence_expression":
            for child in one.named_children:
                flat(child)
        else:
            out.append(one)

    flat(top)
    return out


def _exit(push: Node, source: bytes) -> list[float | None] | None:
    """The numbers pushed onto ``this._dummyList`` since it was emptied, right before ``push``."""
    items = _elements(push)
    at = next((index for index, one in enumerate(items) if one == push), None)
    if at is None:
        return None
    values: list[float | None] = []
    for one in reversed(items[:at]):
        name, arguments = called(one, source)
        function = one.child_by_field_name("function") if one.type == "call_expression" else None
        target = function.child_by_field_name("object") if function is not None else None
        if name == "push" and target is not None and text_of(target, source) == "this._dummyList" and len(arguments) == 1:
            values.append(_number(arguments[0], source))
            continue
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        if one.type == "assignment_expression" and left is not None and right is not None \
                and text_of(left, source) == "this._dummyList" and text_of(right, source) == "[]" and values:
            return list(reversed(values))
        return None
    return None


def _listed_at(node: Node, source: bytes) -> float | None:
    """The exit a portal's place is read from: ``k`` where the place is written
    ``asNumber(getValueForScene(SceneEvents_n, "_PortalsXY")[k][0])``, else None."""
    name, arguments = called(node, source)
    if name == "asNumber" and len(arguments) == 1:
        node = arguments[0]
    inner = node.child_by_field_name("object") if node.type == "subscript_expression" else None
    listed = inner.child_by_field_name("object") if inner is not None and inner.type == "subscript_expression" else None
    if inner is None or listed is None:
        return None
    target_name, target_arguments = called(listed, source)
    if target_name != "getValueForScene" or len(target_arguments) != 2 or target_arguments[1].type != "string"             or literal(target_arguments[1], source) != "_PortalsXY":
        return None
    index = inner.child_by_field_name("index")
    return _number(index, source) if index is not None else None


def _scene(body: Node, source: bytes, portal_type: int) -> dict[str, list[Json]]:
    exits: list[Json] = []
    portals: list[Json] = []
    held: list[Node] = []
    for node in acts_in_order(body):
        name, arguments = called(node, source)
        if name == "push":
            function = node.child_by_field_name("function")
            target = function.child_by_field_name("object") if function is not None else None
            target_name, target_arguments = called(target, source) if target is not None else ("", [])
            if target_name == "getValueForScene" and len(target_arguments) == 2 \
                    and target_arguments[1].type == "string" and literal(target_arguments[1], source) == "_PortalsXY":
                found = _exit(node, source)
                if found is not None:
                    exits.append([*found])
            elif target_name == "getGameAttribute" and target_arguments and target_arguments[0].type == "string" \
                    and literal(target_arguments[0], source) == "dummyActor" and len(arguments) == 1:
                held.append(arguments[0])
        elif name == "createRecycledActor" and len(arguments) >= 3:
            kind, kinds = called(arguments[0], source)
            if kind == "getActorType" and kinds and text_of(kinds[0], source) == str(portal_type):
                portals.append([_number(arguments[1], source), _number(arguments[2], source),
                                _number(held[0], source) if held else None, _listed_at(arguments[1], source)])
        elif node.type == "assignment_expression":
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            if left is not None and right is not None and property_of(left, source) == "dummyActor" \
                    and right.type == "identifier":
                held = []
    return {"exits": exits, "portals": portals}


def _portals(root: Node, source: bytes, portal_type: int) -> Record:
    scenes: dict[str, dict[str, list[Json]]] = {}
    for scene, body in scene_nodes(root):
        found = _scene(body, source, portal_type)
        if found["exits"] or found["portals"]:
            scenes[str(scene)] = found
    if not any(one["exits"] for one in scenes.values()):
        raise FactNotFound("no scene lists an exit in _PortalsXY")
    return {"scenes": {name: dict(found) for name, found in scenes.items()}}


#: A map test, ``N == CurrentMap``, as one part of a guard.
MAP_TEST = ("$map == CurrentMap", {"map": Int()})


#: Every call of the block that makes a monster.
CREATED = (
    "((call_expression function: (member_expression property: (property_identifier) @p)"
    ' arguments: (arguments . (string) @id)) @call (#eq? @p "_customBlock_CreateMonster"))'
)


@dataclass(frozen=True, eq=False)
class MapDrops:
    """``{"drops": {map: [monster, ...]}}``, as the module says. Compared and hashed as itself."""

    def __call__(self, root: Node, source: bytes) -> Record:
        inside = [(body.start_byte, body.end_byte) for _scene, body in scene_nodes(root)]
        drops: dict[str, list[str]] = {}
        for one in matches(root, CREATED):
            call, monster = one["call"], _word(literal(one["id"], source))
            if monster is None or any(low <= call.start_byte < high for low, high in inside):
                continue
            for guard in guarded_by(call, source):
                tested = [read_on(MAP_TEST[0], part, MAP_TEST[1]) for part in and_parts(canonical_of(guard))]
                for found in tested:
                    if found is not None:
                        drops.setdefault(str(found["map"]), []).append(monster)
        return {"drops": {key: list(dict.fromkeys(ids)) for key, ids in drops.items()}}
