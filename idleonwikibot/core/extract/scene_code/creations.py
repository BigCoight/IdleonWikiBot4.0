"""The actors a scene makes as it loads, with the settings and picture it gives each."""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import (
    INIT,
    PUSH,
    _handler,
    _number,
    _scene_bodies,
    _unconditional,
)

CREATE_ACTOR = b"createRecycledActor"


GET_ACTOR_TYPE = b"getActorType"


#: The list a scene fills with a new actor's settings just before making it.
SETTINGS = b"dummyActor"


#: The attribute a scene puts a new actor's picture in, immediately before
#: making it. `GrasslandaTown` writes ``"Smile"`` there and then creates the
#: `Scenery3` at (188, 71); drawing that actor as its sprite's default puts a
#: campfire on a map that has none.
PICTURE = b"DummyText3"


@dataclass(frozen=True)
class Creation:
    """One actor a map's ``init`` makes that its file never placed."""

    #: The actor type, as ``resources.mbs`` numbers it.
    type_id: int
    x: float
    y: float
    #: What the scene pushed onto ``dummyActor`` just before making it, in
    #: order. The new actor's behaviour reads its own settings straight out of
    #: that list -- a portal takes ``[portalID, flip, killsLeft]`` -- so this is
    #: how one instance differs from another of the same type.
    parameters: tuple[float, ...] = ()
    #: Which picture it shows, from the attribute the scene sets just before
    #: making it. Empty where the scene set none, and then nothing states what
    #: the new actor looks like.
    animation: str = ""


def find_scene_creations(tree: Tree) -> dict[int, tuple[Creation, ...]]:
    """``scene id -> the actors its ``init`` creates at a stated place``.

    A map file lists what the editor put on the map, and the game adds to it as
    the map loads::

        c.createRecycledActor(c.getActorType(47), 288, 316, 0)

    Type 47 is `Portal`, and **2 portals are placed across all 161 map files
    while 303 are created this way across 153 maps** -- so a picture built from
    the file alone has no way out of the map in it. There are 1,719 such calls
    in all, 1,608 of them in ``init``.

    Only calls that state their position as a literal are read: the rest put the
    actor where the game works out at run time, and a plausible position is
    worse than an absent one. Only ``init``, for the same reason the arranging
    calls are, and only unconditional ones -- an event portal that appears in
    one state should not be drawn as though it were always there.
    """
    found: dict[int, list[Creation]] = {}
    scenes = _scene_bodies(tree)
    for at, one in sorted(_creations(tree)):
        for scene_id, start, end in scenes:
            if start <= at < end:
                found.setdefault(scene_id, []).append(one)
                break
    return {scene: tuple(made) for scene, made in found.items() if made}


def _creations(tree: Tree) -> list[tuple[int, Creation]]:
    """Every literal ``createRecycledActor`` in a scene's ``init``.

    The settings each new actor is given are pushed onto ``dummyActor``
    immediately before it is made, and the list is emptied between one actor and
    the next::

        dummyActor = [], dummyActor.push(-1), dummyActor.push(0),
        dummyActor.push(0), createRecycledActor(getActorType(47), 3, 234, 2)

    So the three calls are replayed in the order the bundle writes them --
    emptied, pushed, made -- and whatever is in the list when an actor is made
    is what that actor gets.
    """
    found: list[tuple[int, Creation]] = []
    holding: list[float] = []
    showing = ""
    for at, kind, value, text, node in sorted(_creation_events(tree)):
        if kind == "reset":
            holding = []
        elif kind == "push" and value is not None:
            holding.append(value)
        elif kind == "picture":
            showing = text
        elif kind == "make" and node is not None:
            one = _one_creation(node)
            if one is not None:
                found.append(
                    (
                        at,
                        Creation(one.type_id, one.x, one.y, tuple(holding), showing),
                    )
                )
            # **The picture names the actor made next and nothing after it.**
            # The attribute is not cleared by the game -- the new actor's
            # behaviour reads it as it starts -- but a type that does not read
            # it would inherit whatever the last one was told. `GrasslandaTown`
            # sets `"Smile"` for a `Scenery3` and then makes three portals,
            # which name their own picture from their own settings; carrying it
            # forward would paint all three of them a smile.
            showing = ""
    return found


def _creation_events(
    tree: Tree,
) -> list[tuple[int, str, float | None, str, Node | None]]:
    """Emptying, pushing, naming and making, in the order they are written."""
    found: list[tuple[int, str, float | None, str, Node | None]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            if left is not None and left.type == "member_expression":
                name = left.child_by_field_name("property")
                if name is not None and name.text == SETTINGS:
                    found.append((node.start_byte, "reset", None, "", None))
                elif name is not None and name.text == PICTURE:
                    right = node.child_by_field_name("right")
                    if right is not None and right.type == "string":
                        found.append(
                            (node.start_byte, "picture", None, nodes.own_text(right)[1:-1], None)
                        )
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            if function is not None and function.type == "member_expression":
                name = function.child_by_field_name("property")
                subject = function.child_by_field_name("object")
                if name is not None and name.text == CREATE_ACTOR:
                    found.append((node.start_byte, "make", None, "", node))
                elif (
                    name is not None
                    and name.text == PUSH
                    and subject is not None
                    and SETTINGS in (subject.text or b"")
                ):
                    arguments = nodes.call_arguments(node)
                    value = _number(arguments[0]) if len(arguments) == 1 else None
                    found.append((node.start_byte, "push", value, "", None))
        stack.extend(node.children)
    return found


def _one_creation(node: Node) -> Creation | None:
    """``createRecycledActor(getActorType(<n>), <x>, <y>, ...)``, or ``None``."""
    arguments = nodes.call_arguments(node)
    if len(arguments) < 3:
        return None
    which = arguments[0]
    if which.type != "call_expression":
        return None
    inner = which.child_by_field_name("function")
    if inner is None or inner.type != "member_expression":
        return None
    named = inner.child_by_field_name("property")
    if named is None or named.text != GET_ACTOR_TYPE:
        return None
    got = nodes.call_arguments(which)
    if len(got) != 1 or got[0].type != "number":
        return None
    x, y = _number(arguments[1]), _number(arguments[2])
    if x is None or y is None:
        return None
    if _handler(node) != INIT or not _unconditional(node):
        return None
    return Creation(type_id=int(nodes.own_text(got[0])), x=x, y=y)
