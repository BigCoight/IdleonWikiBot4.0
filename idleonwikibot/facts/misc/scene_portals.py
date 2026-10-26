"""Each map's exits and the portals its scene makes, from the scenes' own code.

A scene's ``init`` lists its exits in ``_PortalsXY``, one entry each, in the
order of the map's ``SceneTransitions``::

    this._dummyList = [], this._dummyList.push(74), this._dummyList.push(308),
    this._dummyList.push(9), ... getValueForScene(SceneEvents_n, "_PortalsXY").push(this._dummyList)

an entry being the exit's x, y and the transition's destination number. It
makes a portal (actor type 47) for an exit with the portal's settings pushed
just before, the first being its ``_PortalID``::

    dummyActor = [], dummyActor.push(0), dummyActor.push(1), ...
    createRecycledActor(getActorType(47), 884, 506, 2)

The portal behaviour gates the portal on ``KillsLeft2Advance[map][_PortalID]``,
the map's ``MapDetails[map][0][_PortalID]`` kills; ``-1`` is no requirement.

The record keeps, per scene, every exit's numbers and every portal's position
and ID, each in the order the scene writes them. A position or ID the scene
computes rather than writes is ``None``. Which portal is which exit is the
repository's to settle.

Each scene's body is walked on the syntax tree in the code's order.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import cast

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.code_literals import (
    literal,
    matched_quietly,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
    remembered,
)
from idleonwikibot.core.extract.scene_code.common import _scene_bodies
from idleonwikibot.models.base import Model

#: The actor type a portal is.
PORTAL_TYPE = 47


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


def in_order(node: Node) -> Iterator[Node]:
    """Every node under ``node``, in the code's order."""
    stack = [node]
    while stack:
        one = stack.pop()
        yield one
        stack.extend(reversed(one.children))


#: The only nodes a scene's readers act on.
ACTS = "[(call_expression) (assignment_expression)] @act"


def acts_in_order(node: Node) -> list[Node]:
    """Every call and assignment under ``node``, in the order :func:`in_order`
    meets them (an enclosing one first), found by a query and kept for the pass."""
    return remembered(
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


def _scene(body: Node, source: bytes) -> dict[str, list[list[float | None]]]:
    exits: list[list[float | None]] = []
    portals: list[list[float | None]] = []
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
                    exits.append(found)
            elif target_name == "getGameAttribute" and target_arguments and target_arguments[0].type == "string" \
                    and literal(target_arguments[0], source) == "dummyActor" and len(arguments) == 1:
                held.append(arguments[0])
        elif name == "createRecycledActor" and len(arguments) >= 3:
            kind, kinds = called(arguments[0], source)
            if kind == "getActorType" and kinds and text_of(kinds[0], source) == str(PORTAL_TYPE):
                portals.append([_number(arguments[1], source), _number(arguments[2], source),
                                _number(held[0], source) if held else None])
        elif node.type == "assignment_expression":
            left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
            if left is not None and right is not None and property_of(left, source) == "dummyActor" \
                    and right.type == "identifier":
                held = []
    return {"exits": exits, "portals": portals}


def read_scene_portals(root: Node, source: bytes) -> Record:
    """``{"scenes": {scene: {"exits": [...], "portals": [...]}}}``, every scene listing one.

    Raises:
        FactNotFound: If no scene lists an exit.
    """
    scenes = {}
    for scene, body in scene_nodes(root):
        found = _scene(body, source)
        if found["exits"] or found["portals"]:
            scenes[str(scene)] = found
    if not any(one["exits"] for one in scenes.values()):
        raise FactNotFound("no scene lists an exit in _PortalsXY")
    return {"scenes": scenes}


class Scene(Model):
    """One value of ``ScenePortalsRecord.scenes``, by its key."""

    exits: list[list[float]]
    portals: list[list[float | None]]


class ScenePortalsRecord(Model):
    """The ``scene_portals`` record."""

    scenes: dict[str, Scene]


SCENE_PORTALS = Fact(
    name="scene_portals",
    at=WHOLE_FILE,
    about="each scene's exits and the portals it makes, with their portal IDs",
    read=read_scene_portals,
    gives=ScenePortalsRecord,
)
