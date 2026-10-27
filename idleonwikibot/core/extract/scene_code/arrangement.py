"""How a scene's `init` arranges the actors its file placed: position, size, frame, drawing and draw order."""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import (
    INIT,
    _actor_number,
    _handler,
    _number,
    _scene_bodies,
    _unconditional,
)
from idleonwikibot.core.extract.scene_code.questions import Gate, _guard_of

#: The calls that change where an actor is, how big it is, which frame it shows,
#: whether it is drawn and where it sits in the draw order -- paired with how
#: many **leading** arguments of each are numbers worth reading.
#:
#: Leading, because a call carries more than its value. ``growTo`` is written
#: ``growTo(2, 2, .3, t.linear)``: two factors, then how long the change takes
#: and how it eases, neither of which is a size. Requiring every argument to be
#: a number finds none of the 63.
ARRANGING: dict[str, int] = {
    "setX": 1,
    "setY": 1,
    "growTo": 2,
    "setCurrentFrame": 1,
    "disableActorDrawing": 0,
    "enableActorDrawing": 0,
    "recycleActor": 0,
    "sendToBack": 0,
    "bringToFront": 0,
    "moveToTop": 0,
    "moveToBottom": 0,
}


#: Calls whose argument is not a number and is still worth reading. Each reader
#: returns the numbers to record or ``None`` to refuse the call outright.
#:
#: **No ``setZIndex`` in the game takes a number.** All 13 are
#: ``<some actor>.getZIndex() + 1``, so requiring a number finds none of them
#: and leaves the field set on nothing. Nine name an actor: three name one of the
#: same map by its own number, which is an order this can keep, and five name
#: ``OriginPixelActor[0]``, which is the player -- who is not in the map file
#: and not in a picture of it, so those are refused rather than guessed at.
SPECIAL = ("setZIndex", "setFilter")


@dataclass
class Arrangement:
    """What a map's ``init`` does to one actor its file placed.

    Every field holds ``None`` or its neutral value where the code says nothing,
    so an actor no call reaches arranges itself exactly as the file states.
    """

    #: Where ``setX``/``setY`` put it. The file's position is a starting value
    #: the code overrides, so these replace it rather than adding to it.
    x: float | None = None
    y: float | None = None
    #: What ``growTo`` scales it by. **A negative factor is a flip**, not a
    #: negative size: one map grows an actor by ``(-2, 2)`` to face it the other
    #: way, and taking the absolute value would mirror it back.
    grow_x: float = 1.0
    grow_y: float = 1.0
    #: Which frame ``setCurrentFrame`` stops it on.
    frame: int | None = None
    #: Whether it is drawn at all.
    drawn: bool = True
    #: Which call took it out. ``disableActorDrawing`` hides it and
    #: ``recycleActor`` removes it outright; a page has to say which rather than
    #: let the actor go quietly missing.
    removed: str = ""
    #: Which call *might* have taken it out. A removal inside an ``if`` or a
    #: ternary happens only in the state the game was in when it ran, and
    #: applying it regardless empties a map of furniture a player can see:
    #: ``Scenery 11`` on `GrasslandaTown` is a chest that a screenshot shows and
    #: that a conditional ``disableActorDrawing`` names. Kept as a candidate,
    #: the way a conditional ``setAnimation`` keeps both of its names.
    removed_maybe: str = ""
    #: What the map asks before removing it -- **every** such question, not
    #: the last one. A map can ask more than one and remove the actor if any
    #: holds: `Town_Marble` on `GrasslandaTown` is taken out both before its
    #: NPC's dialogue reaches three and afterwards when the actor's own
    #: `_HideMarble` is set, and keeping only one of those answers the wrong
    #: question.
    removed_when: tuple[Gate, ...] = ()
    #: Handlers other than ``init`` that remove it, with what they ask. The
    #: picture follows ``init`` only -- everything else is a moment rather
    #: than the map -- but a removal a frame later is why a picture can show
    #: something a player never sees, and that is worth saying rather than
    #: leaving a reader to find it against their own game. `Town_Marble` on
    #: `GrasslandaTown` is exactly this: `init` keeps it and
    #: ``_event_Updating`` takes it away.
    removed_running: tuple[tuple[str, str], ...] = ()
    #: The degrees ``setFilter`` turns the actor's colours by. Every filter a
    #: map's ``init`` applies is ``createHueFilter(<degrees>)`` on one actor,
    #: so this is a hue rotation and nothing else; a filter of any other kind
    #: is refused rather than recorded as a rotation of nothing.
    hue: float | None = None
    #: The instance this one is drawn beside, and on which side. ``(5, 1)`` is
    #: ``setZIndex(getActor(5).getZIndex() + 1)`` -- immediately in front of
    #: actor 5. Only where the call names an actor of this map: the five that
    #: name the player are refused, since a map picture has no player to
    #: measure from.
    beside: tuple[int, int] | None = None
    #: What the code does to its place in the draw order, and **where in the
    #: handler it said so**. Each ``sendToBack`` puts that actor behind
    #: everything at the moment it runs, so of two actors sent back the later
    #: call ends up further back. No map sends exactly one -- 148 of the 157
    #: that send any send two -- so the order of the calls decides every one of
    #: them and keeping only a flag would settle none.
    to_back: bool = False
    to_front: bool = False
    ordered_at: int = 0

    @property
    def touched(self) -> bool:
        """Whether the code says anything about this actor at all."""
        return (
            self.x is not None
            or self.y is not None
            or self.grow_x != 1.0
            or self.grow_y != 1.0
            or self.frame is not None
            or not self.drawn
            or self.to_back
            or self.to_front
            or self.hue is not None
            or self.beside is not None
        )


def find_scene_arrangement(tree: Tree) -> dict[int, dict[int, Arrangement]]:
    """``scene id -> instance id -> what that scene's ``init`` does to it``.

    Args:
        tree: The parsed bundle.

    Returns:
        Only the instances a scene's ``init`` reaches. An instance absent from
        the mapping is one nothing arranges, which is said by its absence rather
        than by a row of neutral values.
    """
    found: dict[int, dict[int, Arrangement]] = {}
    scenes = _scene_bodies(tree)
    # Sorted, because two calls can set the same thing and the later one is what
    # the actor ends up with, exactly as it would be when the handler runs.
    for at, instance, method, values, sure, gate, handler in sorted(
        _edits(tree), key=lambda one: one[0]
    ):
        for scene_id, start, end in scenes:
            if start <= at < end:
                one = found.setdefault(scene_id, {}).setdefault(instance, Arrangement())
                if handler == INIT:
                    _arrange(one, method, values, at, sure, gate)
                else:
                    one.removed_running = (
                        *one.removed_running,
                        (handler, gate.text if gate else "always"),
                    )
                break
    return found


def _arrange(
    one: Arrangement,
    method: str,
    values: tuple[float, ...],
    at: int,
    sure: bool,
    gate: Gate | None = None,
) -> None:
    """Record one call against an actor's arrangement.

    ``sure`` is whether the call runs every time the map loads. A conditional
    removal is kept as a candidate rather than applied: the game decides it from
    state this cannot see, and guessing wrongly takes furniture out of a picture
    that a player can plainly see in the game.
    """
    if method == "setX":
        one.x = values[0]
    elif method == "setY":
        one.y = values[0]
    elif method == "growTo":
        one.grow_x, one.grow_y = values[0], values[1]
    elif method == "setCurrentFrame":
        one.frame = int(values[0])
    elif method == "setZIndex":
        one.beside = (int(values[0]), int(values[1]))
    elif method == "setFilter":
        one.hue = values[0]
    elif method == "enableActorDrawing":
        # One actor in the game: an `init` that hides it and shows it again,
        # both times unconditionally. Where either arm is conditional this says
        # nothing, because the hiding is kept as a candidate rather than
        # applied and there is nothing to take back.
        if sure:
            one.drawn, one.removed = True, ""
    elif method in ("disableActorDrawing", "recycleActor"):
        if sure:
            one.drawn = False
            one.removed = method
        else:
            one.removed_maybe = method
            if gate is not None:
                one.removed_when = (*one.removed_when, gate)
    elif method in ("sendToBack", "moveToBottom"):
        one.to_back, one.to_front, one.ordered_at = True, False, at
    elif method in ("bringToFront", "moveToTop"):
        one.to_front, one.to_back, one.ordered_at = True, False, at


def _edits(
    tree: Tree,
) -> list[tuple[int, int, str, tuple[float, ...], bool, Gate | None, str]]:
    """Every arranging call in a scene's ``init``, with where it was."""
    found: list[tuple[int, int, str, tuple[float, ...], bool, Gate | None, str]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            one = _one_edit(node)
            if one is not None:
                found.append(one)
        stack.extend(node.children)
    return found


def _one_edit(
    node: Node,
) -> tuple[int, int, str, tuple[float, ...], bool, Gate | None, str] | None:
    """One arranging call on a named actor inside ``init``, or ``None``.

    Two shapes, because the game writes both. Most are
    ``c.getActor(14).setY(374)``, where the actor is the subject; ``recycleActor``
    is ``c.recycleActor(c.getActor(31))``, where it is the argument. Reading only
    the first shape finds none of the 27 actors a map removes as it loads.
    """
    function = node.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None:
        return None
    method = nodes.own_text(name)
    if method not in ARRANGING and method not in SPECIAL:
        return None
    needed = ARRANGING.get(method, 0)
    arguments = nodes.call_arguments(node)
    values: tuple[float, ...] = ()

    instance = _actor_number(function.child_by_field_name("object"))
    if instance is None:
        # The actor is the argument rather than the subject.
        if method in SPECIAL or needed or len(arguments) != 1:
            return None
        instance = _actor_number(arguments[0])
        if instance is None:
            return None
    elif method in SPECIAL:
        special = _beside(arguments) if method == "setZIndex" else _hue(arguments)
        if special is None:
            return None
        values = special
    elif needed:
        if len(arguments) < needed:
            return None
        read = [_number(one) for one in arguments[:needed]]
        # `setY(getActor(3).getY() - 40)` is a value the game works out as it
        # runs. Refused, not guessed at.
        if any(one is None for one in read):
            return None
        values = tuple(one for one in read if one is not None)
    handler = _handler(node)
    # A removal outside `init` is not applied and is still worth recording;
    # anything else outside `init` is animation and is dropped here.
    if handler != INIT and method not in ("disableActorDrawing", "recycleActor"):
        return None
    sure = _unconditional(node)
    return (
        node.start_byte,
        instance,
        method,
        values,
        sure,
        None if sure else _guard_of(node),
        handler,
    )


def _beside(arguments: list[Node]) -> tuple[float, ...] | None:
    """``setZIndex(getActor(N).getZIndex() + k)`` as that actor and the step.

    Returns:
        ``None`` unless the call reads one actor of this map. A depth measured
        from ``OriginPixelActor`` is the player's, and a map picture has no
        player to measure from; a depth worked out any other way is refused for
        the same reason a computed position is.
    """
    if len(arguments) != 1 or arguments[0].type != "binary_expression":
        return None
    node = arguments[0]
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    operator = node.child_by_field_name("operator")
    if left is None or right is None or operator is None:
        return None
    step = _number(right)
    if step is None or nodes.own_text(operator) not in ("+", "-"):
        return None
    if left.type != "call_expression":
        return None
    function = left.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None or nodes.own_text(name) != "getZIndex":
        return None
    other = _actor_number(function.child_by_field_name("object"))
    if other is None:
        return None
    return (float(other), step if nodes.own_text(operator) == "+" else -step)


def _hue(arguments: list[Node]) -> tuple[float, ...] | None:
    """``setFilter([createHueFilter(<degrees>)])`` as those degrees.

    Returns:
        ``None`` for a filter of any other kind, or for a list of more than one.
        Every filter a map's ``init`` applies is a single hue rotation, and
        recording a brightness filter as a rotation of nothing would draw the
        actor in a colour nothing asked for.
    """
    if len(arguments) != 1 or arguments[0].type != "array":
        return None
    inside = [one for one in arguments[0].children if one.is_named]
    if len(inside) != 1 or inside[0].type != "call_expression":
        return None
    function = inside[0].child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None or nodes.own_text(name) != "createHueFilter":
        return None
    made = nodes.call_arguments(inside[0])
    if len(made) != 1:
        return None
    degrees = _number(made[0])
    return None if degrees is None else (degrees,)
