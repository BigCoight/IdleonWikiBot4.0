"""What a map's own code says about how it looks, which its file does not.

A ``scene-<id>.mbs`` places an actor and states its position, scale, layer and
order, and nothing about its appearance beyond which actor type it is -- see
:mod:`extract.maps`. It says nothing at all about the ground those actors stand
on. Both answers are in the map's own compiled behaviour,
``scripts.SceneEvents_<id>``, and this reads the two of them.

**Which picture each thing shows.** The actor type names one sprite and the
sprite has up to 121 animations, so the map alone cannot say whether a piece of
``Scenery`` is a shop or an anvil.

**The scene's own compiled behaviour says it, by instance.** Each map has a
``scripts.SceneEvents_<id>`` in the bundle, and inside it::

    c.getActor(3).setAnimation("Woodsman")
    c.getActor(7).setAnimation("Furnace")

``getActor(3)`` is the instance's ``aid``, which is the number the map file gives
it and the number in its name. So the two halves join on a number both sides
state, and nothing here has to be inferred from position or from order.

**This is a different source from the map file and is kept apart from it.**
Anything reading it gets a name that came from the game's code rather than from
the map, and :mod:`extract.maps` records it under a field that says so. Two ways
it falls short, both counted rather than smoothed over:

* **A call can be conditional.** ``x ? setAnimation("Tired_Mole") :
  setAnimation("Clown")`` gives an instance two candidates, and both are kept --
  picking one would be choosing a picture the game chooses at run time.
* **Not every instance is named.** The ones that are not are left with nothing,
  which is the honest answer for an instance whose picture this cannot reach.
  It is not a shape this reader misses: **every one of the 351
  ``getActor(...).setAnimation`` calls in the bundle takes a string literal**,
  so an instance with nothing here has nothing to find.

**Which terrain it is drawn on.** A map is one painted image -- the earth, the
platforms, the trees -- and the scene names it by number::

    a.engine.getGameAttribute("Platforms")[1] = 10

which the ``Backgrounds`` actor turns into ``Plat10.png``. The game ships 217 of
those. Nothing in the map file mentions any of it, and without it a decoded map
comes out as its furniture and its people floating on an empty background.

**How it is arranged.** ``setAnimation`` is one of ten calls a scene makes on an
actor its file placed, and the other nine are just as much a statement about how
the map looks::

    c.getActor(14).setY(374)
    c.getActor(14).growTo(2, 2, 0)
    c.getActor(31).recycleActor()

A picture built from the file alone draws the first at a position the game
overrides, the second at half the size, and the third at all. There are **1,495
such calls across 161 map behaviours**, and every one of them joins to an actor
the file places.

**Only ``init`` counts.** It runs once as the map loads, so what it says is the
arrangement the map has when a player arrives. The same calls appear in
``_event_Drawing`` and the rest, where they are animation rather than layout --
of 309 ``setY`` calls, 277 are in ``init`` and the other 32 move something while
the game is played. A picture that honoured those would be drawing one moment
rather than a place.

Calls are attributed to a scene by **which scene's prototype they sit inside**,
not by which one is nearest. ``scripts.ActorEvents_*`` also calls ``getActor``,
and an actor behaviour's call is about whichever scene is loaded -- so
attributing by proximity would put one map's furniture on another's.
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import find_module_aliases

#: How the bundle names a map's own behaviour.
SCENE_PREFIX = "scripts.SceneEvents_"

#: The handler that runs once as the map loads. Everything else is animation.
INIT = "init"

#: The calls that change where an actor is, how big it is, which frame it shows,
#: whether it is drawn and where it sits in the draw order -- paired with how
#: many **leading** arguments of each are numbers worth reading.
#:
#: Leading, because a call carries more than its value. ``growTo`` is written
#: ``growTo(2, 2, .3, t.linear)``: two factors, then how long the change takes
#: and how it eases, neither of which is a size. Requiring every argument to be
#: a number found none of the 63.
ARRANGING: dict[str, int] = {
    "setX": 1,
    "setY": 1,
    "growTo": 2,
    "setCurrentFrame": 1,
    "setZIndex": 1,
    "disableActorDrawing": 0,
    "recycleActor": 0,
    "sendToBack": 0,
    "bringToFront": 0,
    "moveToTop": 0,
    "moveToBottom": 0,
}

#: The calls this looks for, compared as bytes because the walk visits every
#: node of a 25 MB bundle.
GET_ACTOR = b"getActor"
SET_ANIMATION = b"setAnimation"
GET_ATTRIBUTE = b"getGameAttribute"
PROTOTYPE = b"prototype"

#: The attribute holding the map's terrain, and the slot of it the drawing
#: reads. Slot 0 is written beside it and is not what names a picture.
PLATFORMS = '"Platforms"'
PLATFORM_SLOT = 1

#: What the ``Backgrounds`` actor makes of that number. The game also has a
#: ``PlatE<n>`` for an event and a ``Plat144_<x>`` for one map with a variant,
#: and neither is what a map is normally drawn on.
PLATFORM_IMAGE = "Plat{number}.png"


def find_scene_animations(tree: Tree) -> dict[int, dict[int, tuple[str, ...]]]:
    """``scene id -> instance id -> the animations its scene code names``.

    Args:
        tree: The parsed bundle.

    Returns:
        Only the instances a scene names. An instance absent from the mapping is
        one nothing reaches, said by its absence rather than by a default.
    """
    found: dict[int, dict[int, list[str]]] = {}
    scenes = _scene_bodies(tree)
    # Sorted, because the walk visits siblings back to front and the order of
    # the candidates is part of the answer: a caller drawing one of them draws
    # the first, which should be the first the code states.
    for at, instance, name in sorted(_calls(tree)):
        for scene_id, start, end in scenes:
            if start <= at < end:
                held = found.setdefault(scene_id, {}).setdefault(instance, [])
                if name not in held:
                    held.append(name)
                break
    return {
        scene: {instance: tuple(names) for instance, names in inner.items()}
        for scene, inner in found.items()
        if inner
    }


def find_scene_platforms(tree: Tree) -> dict[int, int]:
    """``scene id -> the number of the terrain picture it is drawn on``.

    Args:
        tree: The parsed bundle.

    Returns:
        Only the maps that name one, and only where they name exactly one. A
        scene that sets the number twice is left out rather than resolved: the
        second write is a map that changes its own ground while it runs, and
        picking either would be this deciding which.
    """
    found: dict[int, list[int]] = {}
    scenes = _scene_bodies(tree)
    for at, number in sorted(_platforms(tree)):
        for scene_id, start, end in scenes:
            if start <= at < end:
                held = found.setdefault(scene_id, [])
                if number not in held:
                    held.append(number)
                break
    return {scene: held[0] for scene, held in found.items() if len(held) == 1}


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
    #: What the code does to its place in the draw order, and **where in the
    #: handler it said so**. Each ``sendToBack`` puts that actor behind
    #: everything at the moment it runs, so of two actors sent back the later
    #: call ends up further back. No map sends exactly one -- 148 of the 157
    #: that send any send two -- so the order of the calls decides every one of
    #: them and keeping only a flag would settle none.
    to_back: bool = False
    to_front: bool = False
    ordered_at: int = 0
    z_index: int | None = None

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
            or self.z_index is not None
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
    for at, instance, method, values, sure in sorted(_edits(tree)):
        for scene_id, start, end in scenes:
            if start <= at < end:
                one = found.setdefault(scene_id, {}).setdefault(instance, Arrangement())
                _arrange(one, method, values, at, sure)
                break
    return found


def _arrange(
    one: Arrangement, method: str, values: tuple[float, ...], at: int, sure: bool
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
        one.z_index = int(values[0])
    elif method in ("disableActorDrawing", "recycleActor"):
        if sure:
            one.drawn = False
            one.removed = method
        else:
            one.removed_maybe = method
    elif method in ("sendToBack", "moveToBottom"):
        one.to_back, one.to_front, one.ordered_at = True, False, at
    elif method in ("bringToFront", "moveToTop"):
        one.to_front, one.to_back, one.ordered_at = True, False, at


def _edits(tree: Tree) -> list[tuple[int, int, str, tuple[float, ...], bool]]:
    """Every arranging call in a scene's ``init``, with where it was."""
    found: list[tuple[int, int, str, tuple[float, ...], bool]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            one = _one_edit(node)
            if one is not None:
                found.append(one)
        stack.extend(node.children)
    return found


def _one_edit(node: Node) -> tuple[int, int, str, tuple[float, ...], bool] | None:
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
    method = _text(name)
    if method not in ARRANGING:
        return None
    needed = ARRANGING[method]
    arguments = _arguments(node)
    values: tuple[float, ...] = ()

    instance = _actor_number(function.child_by_field_name("object"))
    if instance is None:
        # The actor is the argument rather than the subject.
        if needed or len(arguments) != 1:
            return None
        instance = _actor_number(arguments[0])
        if instance is None:
            return None
    elif needed:
        if len(arguments) < needed:
            return None
        read = [_number(one) for one in arguments[:needed]]
        # `setZIndex(getGameAttribute("OriginPixelActor")[0].getZIndex())` is a
        # value the game works out as it runs. Refused, not guessed at.
        if any(one is None for one in read):
            return None
        values = tuple(one for one in read if one is not None)
    if _handler(node) != INIT:
        return None
    return node.start_byte, instance, method, values, _unconditional(node)


def _unconditional(node: Node) -> bool:
    """Whether this call runs every time its handler does.

    A call inside an ``if`` or a ternary runs only in the state the game was in.
    The minified bundle writes both as ``a && b()`` and ``a ? b() : c()`` as
    often as it writes a statement, so the test is on the shape rather than on
    the keyword.
    """
    up: Node | None = node
    while up is not None:
        if up.type == "pair":
            return True  # Reached the handler without passing a branch.
        if up.type in (
            "if_statement",
            "ternary_expression",
            "switch_statement",
            "for_statement",
            "while_statement",
        ):
            return False
        if up.type == "binary_expression":
            operator = up.child_by_field_name("operator")
            # `a && b()` is an if, spelled short.
            if operator is not None and _text(operator) in ("&&", "||"):
                return False
        up = up.parent
    return True


def _handler(node: Node) -> str:
    """Which of the behaviour's handlers a call sits in.

    The **outermost** handler-shaped key, not the nearest one. A call inside an
    object literal inside ``init`` still runs in ``init``, and taking the nearest
    ``pair`` would name it after whatever that literal's key happens to be.
    """
    found = ""
    up: Node | None = node
    while up is not None:
        if up.type == "pair":
            key = up.child_by_field_name("key")
            if key is not None:
                text = _text(key).strip('"')
                if text == INIT or text.startswith("_"):
                    found = text
        up = up.parent
    return found


def _arguments(node: Node) -> list[Node]:
    """Every argument of a call, comments left out."""
    arguments = node.child_by_field_name("arguments")
    if arguments is None:
        return []
    return [child for child in arguments.named_children if child.type != "comment"]


def _number(node: Node) -> float | None:
    """One argument as a number, or ``None`` where the game works it out.

    ``-2`` parses as a unary expression rather than as a number, and a flip is
    exactly that, so both shapes are read. Anything else -- ``this._Index``, an
    addition -- is refused rather than guessed at, which leaves the actor where
    the file put it instead of somewhere plausible.
    """
    if node.type not in ("number", "unary_expression"):
        return None
    try:
        return float(_text(node))
    except ValueError:
        return None


def _scene_bodies(tree: Tree) -> list[tuple[int, int, int]]:
    """``(scene id, first byte, last byte)`` for every map behaviour's body.

    The body is the ``<alias>.prototype = ...`` assignment, which is where a
    scene's event handlers live. Taken as a byte span rather than as a node so a
    call can be placed by a comparison rather than by walking upwards.
    """
    aliases = {
        alias: int(name.removeprefix(SCENE_PREFIX))
        for alias, name in find_module_aliases(tree).items()
        if name.startswith(SCENE_PREFIX) and name.removeprefix(SCENE_PREFIX).isdigit()
    }
    found: list[tuple[int, int, int]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            if left is not None and left.type == "member_expression":
                owner = left.child_by_field_name("object")
                name = left.child_by_field_name("property")
                if (
                    owner is not None
                    and name is not None
                    and name.text == PROTOTYPE
                    and owner.type == "identifier"
                    and _text(owner) in aliases
                ):
                    found.append((aliases[_text(owner)], node.start_byte, node.end_byte))
        stack.extend(node.children)
    return sorted(found)


def _calls(tree: Tree) -> list[tuple[int, int, str]]:
    """Every ``getActor(<n>).setAnimation("<name>")``, with where it was."""
    found: list[tuple[int, int, str]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            one = _one_call(node)
            if one is not None:
                found.append(one)
        stack.extend(node.children)
    return found


def _platforms(tree: Tree) -> list[tuple[int, int]]:
    """Every ``getGameAttribute("Platforms")[1] = <n>``, with where it was."""
    found: list[tuple[int, int]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            one = _one_platform(node)
            if one is not None:
                found.append(one)
        stack.extend(node.children)
    return found


def _one_platform(node: Node) -> tuple[int, int] | None:
    """The number one assignment sets the terrain to, or ``None``.

    Only a literal on both sides. A number worked out while the game runs names
    a picture this cannot know, and writing down the expression instead would
    put something that is not a number where the filename wants one.
    """
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    if left is None or right is None or right.type != "number":
        return None
    if left.type != "subscript_expression":
        return None
    index = left.child_by_field_name("index")
    if index is None or index.type != "number" or _text(index) != str(PLATFORM_SLOT):
        return None
    subject = left.child_by_field_name("object")
    if subject is None or subject.type != "call_expression":
        return None
    if _attribute_named(subject) != PLATFORMS:
        return None
    text = _text(right)
    return (node.start_byte, int(text)) if text.isdigit() else None


def _attribute_named(node: Node) -> str | None:
    """The quoted argument of a ``getGameAttribute(...)`` call."""
    function = node.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None or name.text != GET_ATTRIBUTE:
        return None
    argument = _only_argument(node)
    return None if argument is None or argument.type != "string" else _text(argument)


def _one_call(node: Node) -> tuple[int, int, str] | None:
    """The instance and animation of one call, or ``None`` if it is not one."""
    function = node.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None or name.text != SET_ANIMATION:
        return None
    argument = _only_argument(node)
    if argument is None or argument.type != "string":
        return None
    subject = function.child_by_field_name("object")
    if subject is None or subject.type != "call_expression":
        return None
    instance = _actor_number(subject)
    if instance is None:
        return None
    return node.start_byte, instance, _text(argument)[1:-1]


def _actor_number(node: Node | None) -> int | None:
    """The literal ``n`` of a ``getActor(n)`` call, or ``None``.

    Only a literal. ``getActor(this._Index)`` names an instance the code works
    out while it runs, and answering it with the text of the expression would put
    a name that is not a number where a number is expected.

    Takes ``None`` so a caller that does not yet know whether it has a call at
    all can ask, rather than checking the shape twice.
    """
    if node is None or node.type != "call_expression":
        return None
    function = node.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None or name.text != GET_ACTOR:
        return None
    argument = _only_argument(node)
    if argument is None or argument.type != "number":
        return None
    text = _text(argument)
    return int(text) if text.isdigit() else None


def _only_argument(node: Node) -> Node | None:
    """The single argument of a call, or ``None`` where it takes another number."""
    arguments = node.child_by_field_name("arguments")
    if arguments is None:
        return None
    named = [child for child in arguments.named_children if child.type != "comment"]
    return named[0] if len(named) == 1 else None


def _text(node: Node) -> str:
    raw = node.text
    assert raw is not None
    return raw.decode("utf-8", errors="replace")
