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

**How it is arranged.** ``setAnimation`` is one of twenty-five calls a scene
makes on an actor its file placed, and the rest are just as much a statement
about how the map looks::

    c.getActor(14).setY(374)
    c.getActor(14).growTo(2, 2, 0)
    c.getActor(31).recycleActor()

A picture built from the file alone draws the first at a position the game
overrides, the second at half the size, and the third at all. There are **1,496
such calls across 161 map behaviours**, and every one of them joins to an actor
the file places.

**Not every call is layout.** Twelve of the twenty-five are read here; the
others say nothing a still picture can show -- ``fadeTo`` and ``set_alpha`` are
a change over time, ``makeAlwaysSimulate`` is about what the engine keeps
running, and ``getZIndex``, ``getY`` and the other readers ask rather than
tell. A call is read where it changes where an actor is, how big it is, which
picture it shows, what colour it is, whether it is drawn, or where in the draw
order it sits.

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

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.facts import remembered
from idleonwikibot.core.extract.locate import find_module_aliases

#: How the bundle names a map's own behaviour.
SCENE_PREFIX = "scripts.SceneEvents_"

#: How it names an actor type's own behaviour. The number is the **actor type's
#: id**, so `scripts.ActorEvents_83` belongs to the type `resources.mbs` calls
#: `NPCs`.
ACTOR_PREFIX = "scripts.ActorEvents_"

#: The handler that runs once as the map loads. Everything else is animation.
INIT = "init"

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

#: The calls this looks for, compared as bytes because the walk visits every
#: node of a 25 MB bundle.
GET_ACTOR = b"getActor"
SET_ANIMATION = b"setAnimation"
CREATE_ACTOR = b"createRecycledActor"
GET_ACTOR_TYPE = b"getActorType"
GROW_TO = b"growTo"
GET_ANIMATION = b"getAnimation"
SPLIT = b"split"

#: How a behaviour spells one of its own per-instance values.
OWN_VALUE = b"this._"

#: The list a scene fills with a new actor's settings just before making it.
SETTINGS = b"dummyActor"

#: The attribute a scene puts a new actor's picture in, immediately before
#: making it. `GrasslandaTown` writes ``"Smile"`` there and then creates the
#: `Scenery3` at (188, 71); drawing that actor as its sprite's default puts a
#: campfire on a map that has none.
PICTURE = b"DummyText3"

#: The portal type, and the two things its behaviour asks about to settle its
#: colour: which map it stands on and which of that map's portals it is.
PORTAL_TYPE = 47
CURRENT_MAP = b"CurrentMap"
PORTAL_ID = b"_PortalID"

#: The block that says whether the game's seasonal event is running, and
#: the server variable it asks about. **The build names its own event**:
#: which one it is and when it ends are literals compiled into it, so a
#: capture carries the answer and nothing has to be asked of a server.
EVENT_STATUS = "_customBlock_eventStatus"
EVENT_VARIABLE = '"EventActive"'

#: How a gate spells the question "is the event running". Not a container
#: any save holds -- the event is the calendar rather than the account -- so
#: it is named apart and answered from the build and its capture date.
EVENT = "<the event>"

#: What the block returns while the event runs.
EVENT_ON = "On"

#: The slot the deadline is compared against -- a timestamp the save may or
#: may not carry, and which is absent from every save read so far.
EVENT_TIMER = b"NONdummies"
PUSH = b"push"
GET_ATTRIBUTE = b"getGameAttribute"
PROTOTYPE = b"prototype"

#: The attribute holding the map's terrain, and the slot of it the drawing
#: reads. Slot 0 is written beside it and is not what names a picture.
#:
#: The ``Backgrounds`` actor turns that number into ``Plat<n>.png``. The game
#: also ships a ``PlatE<n>`` for an event and a ``Plat144_<x>`` for one map with
#: a variant, and neither is what a map is normally drawn on.
PLATFORMS = '"Platforms"'
PLATFORM_SLOT = 1


#: The actor type whose behaviour hangs a map's parallax picture, and the
#: two lists it builds the map groups in. Its own sprite is two pixels
#: square: like `Backgrounds`, it is something to hang a picture on.
STATIC_BACKGROUND = 81
HOLDER = "_DummyList"
GROUPS = "_AllMapsForAnimationX"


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


@dataclass(frozen=True)
class Question:
    """One thing a map's ``init`` asks of the player's own save.

    ``3 > asNumber(getGameAttribute("NPCdialogue").h.Town_Marble)`` is a test
    that the player has not yet talked past the third line of that NPC's
    dialogue. Both sides are kept as they are written -- the container and the
    path into it on one side, a number and how it is compared on the other --
    so evaluating it is reading one value out of a save and comparing it, and
    nothing here has to know what any of the containers mean.
    """

    container: str
    #: Into the container: ``(249,)`` for a list, ``("Town_Marble",)`` for a
    #: map, ``(0, 0)`` for a list of lists.
    path: tuple[int | str, ...]
    #: How the **number** compares to the value: ``3 > value`` is stored as
    #: ``(3, ">")``, the way the bundle writes it.
    number: float
    operator: str

    def holds(self, value: Any) -> bool | None:
        """Whether this test passes for one save's value, or ``None``.

        ``None`` where the save does not carry the value or carries something
        that will not compare -- a missing answer, said as one, rather than a
        default that decides a picture.
        """
        if value is None:
            return None
        try:
            against = float(value)
        except (TypeError, ValueError):
            return None
        if self.operator in ("==", "==="):
            return self.number == against
        if self.operator in ("!=", "!=="):
            return self.number != against
        if self.operator == ">":
            return self.number > against
        if self.operator == "<":
            return self.number < against
        if self.operator == ">=":
            return self.number >= against
        if self.operator == "<=":
            return self.number <= against
        return None

    def render(self) -> str:
        if self.container == EVENT:
            return (
                "the event is running"
                if self.operator in ("==", "===")
                else "the event is not running"
            )
        into = "".join(
            f"[{one}]" if isinstance(one, int) else f".{one}" for one in self.path
        )
        return f"{self.number:g} {self.operator} {self.container}{into}"


@dataclass(frozen=True)
class Gate:
    """What a map's ``init`` asks before it does something to an actor.

    Kept as the tests it makes **and** as the text it was written in, because
    the two answer different questions: the tests decide what a picture shows
    for a given player, and the text is what a reader compares against their own
    game when the picture surprises them.
    """

    #: As the bundle writes it, for a page to quote.
    text: str
    tests: tuple[Question, ...] = ()
    #: ``and`` where every test must pass, ``or`` where any may.
    joiner: str = "and"

    @property
    def readable(self) -> bool:
        """Whether this can be settled from a save at all.

        False for a guard that calls one of the game's own blocks --
        ``0 == _customBlock_Windwalker("CompassTempest", 0, 0)`` -- which is
        one of the 32 distinct guards and cannot be answered by reading values.
        """
        return bool(self.tests)

    def holds(self, reader: Callable[[str, tuple[int | str, ...]], Any]) -> bool | None:
        """Whether the whole guard passes, or ``None`` if any part is unknown."""
        if not self.tests:
            return None
        answers = [one.holds(reader(one.container, one.path)) for one in self.tests]
        if any(one is None for one in answers):
            return None
        return all(answers) if self.joiner == "and" else any(answers)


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


def find_map_backgrounds(tree: Tree) -> dict[int, int]:
    """``map id -> the number of the parallax picture drawn behind it``.

    A map's sky is a third source again, and it is not in the map file, not in a
    background layer, and not in any sprite. ``StaticBG``'s own sprite is two
    pixels square -- it is a hanger, exactly as ``Backgrounds`` is for the
    ground -- and its behaviour attaches the real picture::

        this._ImgInst = addImgInst(i + "bg.png")

    where ``i`` is which group of maps this one falls in. The behaviour builds
    those groups a push at a time as it starts::

        _DummyList.push(6), _DummyList.push(7), _DummyList.push(10),
        _AllMapsForAnimationX.push(_DummyList)

    so the group's **position** is the number in the filename: maps 6, 7 and 10
    are drawn on ``0bg.png``. The game ships 46 of them.

    Without this a map has clouds and nothing else -- `ySnowaTown`'s declared
    background is sky alone, and its mountains and conifers are all in `35bg.png`
    -- and `zDesertaTown` declares no background layer at all, so it comes out
    with a white sky.

    Returns:
        Only maps named in a group written out as literals. One group is pushed
        at a computed index and the map in it is left out rather than guessed.
    """
    found: dict[int, int] = {}
    bodies = [one for one in _actor_bodies(tree) if one[0] == STATIC_BACKGROUND]
    if not bodies:
        return found
    _, start, end = bodies[0]
    holding: list[int] = []
    groups = 0
    for at, owner, value in sorted(_pushes(tree)):
        if not start <= at < end:
            continue
        if owner.endswith(GROUPS):
            for one in holding:
                found.setdefault(one, groups)
            holding = []
            groups += 1
        elif owner.endswith(HOLDER) and value is not None:
            holding.append(value)
    return found


def _pushes(tree: Tree) -> list[tuple[int, str, int | None]]:
    """Every ``<something>.push(<x>)``, with where it was and its number."""
    found: list[tuple[int, str, int | None]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            if function is not None and function.type == "member_expression":
                name = function.child_by_field_name("property")
                subject = function.child_by_field_name("object")
                if name is not None and name.text == PUSH and subject is not None:
                    arguments = _arguments(node)
                    value = None
                    if len(arguments) == 1 and arguments[0].type == "number":
                        text = _text(arguments[0])
                        value = int(text) if text.isdigit() else None
                    found.append((node.start_byte, _text(subject), value))
        stack.extend(node.children)
    return found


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
                            (node.start_byte, "picture", None, _text(right)[1:-1], None)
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
                    arguments = _arguments(node)
                    value = _number(arguments[0]) if len(arguments) == 1 else None
                    found.append((node.start_byte, "push", value, "", None))
        stack.extend(node.children)
    return found


def _one_creation(node: Node) -> Creation | None:
    """``createRecycledActor(getActorType(<n>), <x>, <y>, ...)``, or ``None``."""
    arguments = _arguments(node)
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
    got = _arguments(which)
    if len(got) != 1 or got[0].type != "number":
        return None
    x, y = _number(arguments[1]), _number(arguments[2])
    if x is None or y is None:
        return None
    if _handler(node) != INIT or not _unconditional(node):
        return None
    return Creation(type_id=int(_text(got[0])), x=x, y=y)


def find_actor_growth(tree: Tree) -> dict[int, tuple[float, float]]:
    """``actor type id -> the size every actor of that type gives itself``.

    A map's ``init`` is not the only thing that resizes an actor. An actor type's
    own behaviour does it too, to every instance of itself in every map::

        "Secretkeeper" != this._NPCname && this.actor.growTo(2, 2, .01, t.linear)

    That is the NPCs, and it is why they come out half size in a picture built
    from the map file and the scene code alone. The measurement says the same:
    of thirteen actors located in five screenshots not one is an NPC, and
    searching again at twice the size puts `Grasslands_Gary` at 5.4 error
    against 50.1.

    **Only a behaviour that resizes itself exactly once is read.** Sixteen of the
    nineteen that grow themselves do it several times over -- `Scenery2` has
    twenty-nine such calls with seven distinct factors -- and which one runs
    depends on state this cannot see. Three are unambiguous, and a guess at the
    other sixteen would be a plausible size, which is worse than none.

    Returns:
        Only those three. A type absent from the mapping is one whose own
        behaviour says nothing this can act on.
    """
    per: dict[int, list[tuple[float, float]]] = {}
    bodies = _actor_bodies(tree)
    for at, factors, node in sorted(_self_growth_nodes(tree), key=lambda one: one[0]):
        if not _holds_by_default(node):
            continue
        for type_id, start, end in bodies:
            if start <= at < end:
                per.setdefault(type_id, []).append(factors)
                break
    return {one: got[0] for one, got in per.items() if len(got) == 1}


def _holds_by_default(node: Node) -> bool:
    """Whether a guarded call runs for an instance nothing has said otherwise of.

    Two guards on self-growth and they are opposites, so which one it is decides
    whether the size belongs to the type at all::

        "Secretkeeper" != this._NPCname && this.actor.growTo(2, 2, ...)
        1 == this._FlipPortal          && this.actor.growTo(-1, 1, ...)

    The first holds for every NPC but one and is a property of the type. The
    second holds only for the portals a map asks to be flipped, and reading it
    as the type's own turns **every** portal in the game back to front.

    So a guard that tests an instance's own value for **equality** is refused --
    it is per-instance state, and :func:`find_scene_creations` carries the value
    that settles it. An inequality, or no guard at all, is the type speaking.
    """
    up: Node | None = node
    while up is not None and up.type != "pair":
        parent = up.parent
        if parent is not None and parent.type == "binary_expression":
            operator = parent.child_by_field_name("operator")
            left = parent.child_by_field_name("left")
            if (
                operator is not None
                and _text(operator) in ("&&", "||")
                and left is not None
                and left.id != up.id
                and _tests_own_value(left)
            ):
                return False
        up = parent
    return True


def _tests_own_value(node: Node) -> bool:
    """Whether a guard asks an instance's own attribute to equal something."""
    stack: list[Node] = [node]
    while stack:
        one = stack.pop()
        if one.type == "binary_expression":
            operator = one.child_by_field_name("operator")
            if operator is not None and _text(operator) in ("==", "===") and (
                OWN_VALUE in (one.text or b"")
            ):
                return True
        stack.extend(one.children)
    return False


@dataclass(frozen=True)
class Event:
    """The seasonal event a build ships, named and dated by the build itself.

    ``_customBlock_eventStatus`` is::

        "CropFun" == getServerVarLoadString("EventActive")
            && (1789974e6 > NONdummies[10] || ...) ? "On" : "NahOff"

    Both halves that matter are literals in the bundle: **which** event this
    build is for and **when** it stops. The server variable only says whether
    that event is the one currently running, which for the build that ships it
    is the same question as whether its deadline has passed -- and the archive
    records when each capture was taken.

    So a picture of a map during an event needs neither a server nor a save:
    **a build that names an event is a build made for it.** Whether the server
    had that event switched on at any given moment is not in the bundle and
    cannot be recovered from it -- and the archive's own date is no help, since
    it records when a build was *captured* rather than when it was live: 1.20a
    and 1.20d are both taken on the same afternoon, minutes apart, and 1.20a
    names an event whose deadline is two months earlier.

    So the event a build names is treated as the event that build shows, which
    is a stated assumption rather than a measurement, and the page says which
    event it was.
    """

    name: str
    #: When it stops, in milliseconds since the epoch, as the bundle writes it.
    #: Recorded because the build states it, and **not used to decide whether
    #: the event is on**: a build ships before its event ends, so a deadline
    #: says when it would stop and not whether it had started.
    until: float


def find_event(tree: Tree) -> Event | None:
    """The event this build ships, or ``None`` where it ships none.

    Returns:
        ``None`` when the block is missing or does not name both an event and a
        deadline -- a build with no event, said as one rather than as an event
        that has already ended.
    """
    node = _event_block(tree)
    if node is None:
        return None
    name, until = "", 0.0
    stack: list[Node] = [node]
    while stack:
        one = stack.pop()
        if one.type == "binary_expression":
            left = one.child_by_field_name("left")
            right = one.child_by_field_name("right")
            operator = one.child_by_field_name("operator")
            if left is not None and right is not None and operator is not None:
                spelt = _text(operator)
                if (
                    spelt in ("==", "===")
                    and left.type == "string"
                    and EVENT_VARIABLE in _text(right)
                ):
                    name = _text(left)[1:-1]
                if spelt == ">" and not until:
                    number = _number(left)
                    if number is not None and EVENT_TIMER in (right.text or b""):
                        until = number
        stack.extend(one.children)
    return Event(name=name, until=until) if name and until else None


def _event_block(tree: Tree) -> Node | None:
    """The body of ``_customBlock_eventStatus``."""
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            if left is not None and _text(left).endswith(EVENT_STATUS):
                return node.child_by_field_name("right")
        stack.extend(node.children)
    return None


def find_portal_pictures(tree: Tree, maps: int = 400) -> dict[tuple[int, int], str]:
    """``(map number, portal id) -> which picture that portal shows``.

    A portal's colour is not the map's to state and not the portal type's
    either: it is a chain of tests on the two things that *are* known about
    every portal -- which map it stands on, and which of that map's portals it
    is::

        50 > CurrentMap
          ? (0 == CurrentMap && 0 == this._PortalID
                ? setAnimation("orange") : setAnimation("green"))
          : 100 > CurrentMap ? ... : ...

    So `GrasslandaTown` is map 0 and its portal 0 is orange while its others are
    green, which is what a screenshot of it shows. Drawing every portal as its
    sprite's default paints them all one colour.

    Both variables are known here -- the map number from `MapName` and the
    portal id from the settings the scene pushes -- so the chain is **evaluated**
    rather than copied out into a table that would rot the next time the game
    adds a world.

    Args:
        tree: The parsed bundle.
        maps: How many map numbers to work the answer out for.

    Returns:
        Only the pairs the chain settles. A test this cannot read leaves that
        pair out, and the portal keeps its sprite's default.
    """
    found: dict[tuple[int, int], str] = {}
    chain = _portal_chain(tree)
    if chain is None:
        return found
    for number in range(maps):
        for portal in range(-1, 5):
            picture = _picture_from(chain, number, portal)
            if picture:
                found[(number, portal)] = picture
    return found


def _portal_chain(tree: Tree) -> Node | None:
    """The ternary in the portal's behaviour that settles its picture."""
    bodies = [one for one in _actor_bodies(tree) if one[0] == PORTAL_TYPE]
    if not bodies:
        return None
    _, start, end = bodies[0]
    best: Node | None = None
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "ternary_expression" and start <= node.start_byte < end:
            text = node.text or b""
            condition = node.child_by_field_name("condition")
            # The colour chain is not the outermost ternary here: that one asks
            # whether the portal is still locked, which is a saved value. The
            # one wanted is the largest whose **own test** is about the map --
            # everything below it is about the map or the portal's own id, and
            # both of those are known.
            asks = condition is not None and CURRENT_MAP in (condition.text or b"")
            if (
                asks
                and text.count(SET_ANIMATION) >= 4
                and (
                    best is None
                    or (best.text or b"").count(SET_ANIMATION) < text.count(SET_ANIMATION)
                )
            ):
                best = node
        stack.extend(node.children)
    return best


def _picture_from(node: Node, number: int, portal: int) -> str:
    """Walk one ternary chain for one map and one portal, or give up.

    Only what the chain actually uses is understood: a number compared to the
    map or to the portal's own id, and those joined with ``&&``. Anything else
    ends the walk without an answer rather than guessing a colour.
    """
    while node is not None and node.type == "ternary_expression":
        condition = node.child_by_field_name("condition")
        held = _holds(condition, number, portal)
        if held is None:
            return ""
        branch = node.child_by_field_name(
            "consequence" if held else "alternative"
        )
        if branch is None:
            return ""
        node = _unwrapped(branch)
    return _named_picture(node) if node is not None else ""


def _unwrapped(node: Node) -> Node:
    """Past any brackets the minifier put around a branch."""
    while node.type == "parenthesized_expression":
        inner = next((one for one in node.named_children), None)
        if inner is None:
            break
        node = inner
    return node


def _named_picture(node: Node) -> str:
    """The name of a ``setAnimation("x")`` at the end of a branch."""
    stack: list[Node] = [node]
    while stack:
        one = stack.pop()
        if one.type == "call_expression":
            function = one.child_by_field_name("function")
            if function is not None and function.type == "member_expression":
                name = function.child_by_field_name("property")
                if name is not None and name.text == SET_ANIMATION:
                    argument = _only_argument(one)
                    if argument is not None and argument.type == "string":
                        return _text(argument)[1:-1]
        stack.extend(one.children)
    return ""


def _holds(node: Node | None, number: int, portal: int) -> bool | None:
    """Whether one test holds, or ``None`` where it cannot be worked out."""
    if node is None:
        return None
    node = _unwrapped(node)
    if node.type != "binary_expression":
        return None
    operator = node.child_by_field_name("operator")
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    spelt = _text(operator)
    if spelt == "&&":
        first, second = _holds(left, number, portal), _holds(right, number, portal)
        if first is None or second is None:
            return None
        return first and second
    value, against = _number(left), _side(right)
    if value is None or against is None:
        return None
    known = number if against == "map" else portal
    if spelt in ("==", "==="):
        return value == known
    if spelt == ">":
        return value > known
    if spelt == "<":
        return value < known
    return None


def _side(node: Node) -> str | None:
    """Which of the two known things a test is about, if either."""
    text = node.text or b""
    if CURRENT_MAP in text:
        return "map"
    if PORTAL_ID in text:
        return "portal"
    return None


def find_actor_animation_growth(
    tree: Tree,
) -> dict[int, dict[str, tuple[float, float]]]:
    """``actor type id -> animation name -> the size it gives itself``.

    Some types resize themselves only for certain pictures, and say which by
    name::

        D.contains("Wheelz Ticketz Event_cardo Chesto ...".split(" "),
                   "" + this.actor.getAnimation()) && this.actor.growTo(2, 2, .01)

    That is `Scenery3`, and without it a card on `GrasslandaTown` comes out at
    half the size of everything around it: the type is one of the sixteen
    whose behaviour grows itself several ways, so :func:`find_actor_growth`
    refuses it -- rightly, because there is no single answer -- and the answer is
    per animation rather than per type.

    **The map's own code already says which animation each actor shows**, so
    the guard is one this can evaluate rather than state the game holds. Only
    two shapes are read, and between them they cover every case in the bundle: a
    membership test against a list written out as a literal, and an equality
    against one name. A guard that tests anything else -- a prefix, a saved
    value -- is not read, and the actor keeps the size its type and its map give
    it.
    """
    found: dict[int, dict[str, tuple[float, float]]] = {}
    bodies = _actor_bodies(tree)
    for at, names, factors in sorted(_named_growth(tree)):
        for type_id, start, end in bodies:
            if start <= at < end:
                for one in names:
                    found.setdefault(type_id, {})[one] = factors
                break
    return found


def _named_growth(tree: Tree) -> list[tuple[int, tuple[str, ...], tuple[float, float]]]:
    """Every self-growth guarded by which animation the actor is showing."""
    found: list[tuple[int, tuple[str, ...], tuple[float, float]]] = []
    for at, factors, node in _self_growth_nodes(tree):
        if _handler(node) != INIT:
            continue
        names = _guarding_animations(node)
        if names:
            found.append((at, names, factors))
    return found


def _guarding_animations(node: Node) -> tuple[str, ...]:
    """The animation names whose presence lets this call run.

    Read off the left of the ``&&`` the call hangs from, which is where the
    minifier puts a guard, or the condition of the ``if`` whose body holds it
    (``if ("Skulls" == getAnimation() || ...) { ... growTo(2, 2) }``). Nothing
    is inferred from position: a name is either written into the list the guard
    tests or compared to ``getAnimation()`` outright.
    """
    up: Node | None = node
    while up is not None and up.type != "pair":
        parent = up.parent
        if parent is not None and parent.type == "if_statement":
            condition = parent.child_by_field_name("condition")
            body = parent.child_by_field_name("consequence")
            if condition is not None and body is not None and body.start_byte <= node.start_byte < body.end_byte:
                names = _animation_names(condition)
                if names:
                    return names
        if parent is not None and parent.type == "binary_expression":
            operator = parent.child_by_field_name("operator")
            left = parent.child_by_field_name("left")
            right = parent.child_by_field_name("right")
            if (
                operator is not None
                and _text(operator) == "&&"
                and left is not None
                and right is not None
                and right.start_byte <= node.start_byte < right.end_byte
            ):
                names = _animation_names(left)
                if names:
                    return names
        up = parent
    return ()


def _animation_names(node: Node) -> tuple[str, ...]:
    """Animation names a guard mentions, from either shape it is written in.

    **The guard must actually ask what the animation is.** A list of strings
    that is never compared against ``getAnimation()`` is some other list, and
    reading it would attach a size to names picked at random.
    """
    if GET_ANIMATION not in (node.text or b""):
        return ()
    found: list[str] = []
    stack: list[Node] = [node]
    while stack:
        one = stack.pop()
        # `"a b c".split(" ")` -- the list the guard tests membership of.
        if one.type == "call_expression":
            function = one.child_by_field_name("function")
            if function is not None and function.type == "member_expression":
                name = function.child_by_field_name("property")
                subject = function.child_by_field_name("object")
                if (
                    name is not None
                    and name.text == SPLIT
                    and subject is not None
                    and subject.type == "string"
                ):
                    found += _text(subject)[1:-1].split(" ")
        # `"fillerzzz" == this.actor.getAnimation()` -- one name on its own.
        if one.type == "binary_expression":
            operator = one.child_by_field_name("operator")
            left = one.child_by_field_name("left")
            right = one.child_by_field_name("right")
            if (
                operator is not None
                and _text(operator) == "=="
                and left is not None
                and right is not None
                and GET_ANIMATION in (one.text or b"")
            ):
                for side in (left, right):
                    if side.type == "string":
                        found.append(_text(side)[1:-1])
        stack.extend(one.children)
    return tuple(one for one in found if one)


def _self_growth_nodes(
    tree: Tree,
) -> list[tuple[int, tuple[float, float], Node]]:
    """As :func:`_self_growth`, keeping the node so a guard can be read."""
    found: list[tuple[int, tuple[float, float], Node]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            if function is not None and function.type == "member_expression":
                name = function.child_by_field_name("property")
                subject = function.child_by_field_name("object")
                if (
                    name is not None
                    and name.text == GROW_TO
                    and subject is not None
                    and _text(subject).endswith(".actor")
                ):
                    arguments = _arguments(node)
                    if len(arguments) >= 2:
                        across = _number(arguments[0])
                        down = _number(arguments[1])
                        if across is not None and down is not None:
                            found.append((node.start_byte, (across, down), node))
        stack.extend(node.children)
    return found


def _self_growth(tree: Tree) -> list[tuple[int, tuple[float, float]]]:
    """Every ``this.actor.growTo(<number>, <number>, ...)``, with where it was."""
    found: list[tuple[int, tuple[float, float]]] = []
    stack: list[Node] = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            if function is not None and function.type == "member_expression":
                name = function.child_by_field_name("property")
                subject = function.child_by_field_name("object")
                if (
                    name is not None
                    and name.text == GROW_TO
                    and subject is not None
                    and _text(subject).endswith(".actor")
                ):
                    arguments = _arguments(node)
                    if len(arguments) >= 2:
                        across = _number(arguments[0])
                        down = _number(arguments[1])
                        if across is not None and down is not None:
                            found.append((node.start_byte, (across, down)))
        stack.extend(node.children)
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
    method = _text(name)
    if method not in ARRANGING and method not in SPECIAL:
        return None
    needed = ARRANGING.get(method, 0)
    arguments = _arguments(node)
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
    if step is None or _text(operator) not in ("+", "-"):
        return None
    if left.type != "call_expression":
        return None
    function = left.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return None
    name = function.child_by_field_name("property")
    if name is None or _text(name) != "getZIndex":
        return None
    other = _actor_number(function.child_by_field_name("object"))
    if other is None:
        return None
    return (float(other), step if _text(operator) == "+" else -step)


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
    if name is None or _text(name) != "createHueFilter":
        return None
    made = _arguments(inside[0])
    if len(made) != 1:
        return None
    degrees = _number(made[0])
    return None if degrees is None else (degrees,)


def _guard_of(node: Node) -> Gate | None:
    """The test this call hangs off, where it hangs off one.

    The nearest branch on the way out to the handler, which is where the
    minifier puts a guard. A condition it packed a run of statements into is
    read as its **last** expression: the rest are side effects that always
    happen, and the last one is the question.
    """
    up: Node | None = node
    while up is not None and up.type != "pair":
        parent = up.parent
        if parent is None:
            break
        if parent.type in ("if_statement", "ternary_expression"):
            condition = parent.child_by_field_name("condition")
            if condition is not None and condition.id != up.id:
                return _gate_from(_last_of(condition))
        if parent.type == "binary_expression":
            operator = parent.child_by_field_name("operator")
            left = parent.child_by_field_name("left")
            if (
                operator is not None
                and _text(operator) in ("&&", "||")
                and left is not None
                and left.id != up.id
            ):
                return _gate_from(left)
        up = parent
    return None


def _last_of(node: Node) -> Node:
    """Past brackets, and to the last expression of a sequence."""
    node = _unwrapped(node)
    if node.type == "sequence_expression":
        children = list(node.named_children)
        if children:
            return _last_of(children[-1])
    return node


def _gate_from(node: Node) -> Gate:
    """One guard, as the tests it makes on the player's own save."""
    text = _text(node)
    joiner = "and"
    parts = [node]
    if node.type == "binary_expression":
        operator = node.child_by_field_name("operator")
        spelt = _text(operator) if operator is not None else ""
        if spelt in ("&&", "||"):
            joiner = "and" if spelt == "&&" else "or"
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            parts = [one for one in (left, right) if one is not None]
    tests = []
    for one in parts:
        made = _question_from(_unwrapped(one))
        if made is None:
            # One part nobody can read makes the whole guard unreadable: a
            # picture must not be decided by half a question.
            return Gate(text=text)
        tests.append(made)
    return Gate(text=text, tests=tuple(tests), joiner=joiner)


def _question_from(node: Node) -> Question | None:
    """``<number> <op> getGameAttribute("X")[i]``, or ``None``."""
    if node.type != "binary_expression":
        return None
    operator = node.child_by_field_name("operator")
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    if operator is None or left is None or right is None:
        return None
    spelt = _text(operator)
    if spelt not in ("==", "===", "!=", "!==", ">", "<", ">=", "<="):
        return None
    asked = _event_question(left, right, spelt)
    if asked is not None:
        return asked
    number = _number(left)
    reads = _save_read(right)
    if number is None or reads is None:
        # The other way round, and the comparison turns with it.
        number, reads = _number(right), _save_read(left)
        spelt = {">": "<", "<": ">", ">=": "<=", "<=": ">="}.get(spelt, spelt)
    if number is None or reads is None:
        return None
    container, path = reads
    return Question(container=container, path=path, number=number, operator=spelt)


def _event_question(left: Node, right: Node, spelt: str) -> Question | None:
    """``"On" == eventStatus()``, as a question about the calendar.

    Not a save read: **the event is the calendar rather than the account**, and
    no save carries it. It is answered from the build, which names its own
    event and its deadline, and from the date the build was captured -- so it is
    given its own container name and left for whoever has both to settle.
    """
    for one, other in ((left, right), (right, left)):
        if one.type != "string" or _text(one)[1:-1] != EVENT_ON:
            continue
        if EVENT_STATUS.encode() not in (other.text or b""):
            continue
        if spelt not in ("==", "===", "!=", "!=="):
            return None
        return Question(container=EVENT, path=(), number=1.0, operator=spelt)
    return None


def _save_read(node: Node) -> tuple[str, tuple[int | str, ...]] | None:
    """What one side reads out of the save, as a container and a path into it.

    ``asNumber(getGameAttribute("TowerInfo")[7])`` is `TowerInfo` at 7;
    ``getGameAttribute("NPCdialogue").h.Town_Marble`` is `NPCdialogue` at
    ``Town_Marble``. The ``h`` is the compiled map's own storage and is not part
    of the path.
    """
    path: list[int | str] = []
    while True:
        node = _unwrapped(node)
        if node.type == "subscript_expression":
            index = node.child_by_field_name("index")
            subject = node.child_by_field_name("object")
            if index is None or subject is None:
                return None
            text = _text(index)
            if index.type == "number" and text.lstrip("-").isdigit():
                path.append(int(text))
            elif index.type == "string":
                path.append(text[1:-1])
            else:
                return None
            node = subject
            continue
        if node.type == "member_expression":
            name = node.child_by_field_name("property")
            subject = node.child_by_field_name("object")
            if name is None or subject is None:
                return None
            spelt = _text(name)
            if spelt != "h":
                path.append(spelt)
            node = subject
            continue
        if node.type == "call_expression":
            function = node.child_by_field_name("function")
            named = (
                function.child_by_field_name("property")
                if function is not None and function.type == "member_expression"
                else None
            )
            if named is not None and named.text == GET_ATTRIBUTE:
                argument = _only_argument(node)
                if argument is None or argument.type != "string":
                    return None
                return _text(argument)[1:-1], tuple(reversed(path))
            # `asNumber(...)` and its like wrap the read and change nothing.
            arguments = _arguments(node)
            if len(arguments) != 1:
                return None
            node = arguments[0]
            continue
        return None


def _unconditional(node: Node) -> bool:
    """Whether this call runs every time its handler does.

    **Which side of the branch matters, and it is easy to get wrong.** A test is
    always evaluated; only what hangs off it is conditional. The minifier leans
    on that hard: `GrasslandaTown` creates its three portals inside an ``if``
    whose condition is a sequence of **387 expressions**, the last of which is
    the actual test::

        if (..., createRecycledActor(getActorType(47), 3, 234, 2), ...,
            "On" == eventStatus() && 0 == CurrentMap) { ... }

    Those portals run every time. Treating the whole ``if`` as a guard refuses
    them and leaves every map without a way out of it.

    So the walk asks which child it came up through: the condition of an ``if``
    or a ternary, or the left of an ``&&``, is on the always-run side; the body,
    either arm, or the right of an ``&&`` is not. A loop is refused outright --
    its body may run no times at all.
    """
    up: Node | None = node
    while up is not None:
        parent = up.parent
        if parent is None or parent.type == "pair":
            return True  # Reached the handler without hanging off a test.
        if parent.type in ("if_statement", "ternary_expression"):
            condition = parent.child_by_field_name("condition")
            if condition is None or condition.id != up.id:
                return False
        elif parent.type in ("for_statement", "while_statement", "switch_statement"):
            return False
        elif parent.type == "binary_expression":
            operator = parent.child_by_field_name("operator")
            if operator is not None and _text(operator) in ("&&", "||"):
                left = parent.child_by_field_name("left")
                if left is None or left.id != up.id:
                    return False
        up = parent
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
    return _bodies(tree, SCENE_PREFIX)


def _actor_bodies(tree: Tree) -> list[tuple[int, int, int]]:
    """``(actor type id, first byte, last byte)`` for every actor behaviour.

    The number in ``scripts.ActorEvents_83`` is the **actor type's** id, the one
    ``resources.mbs`` gives a name and a sprite to -- not the ``eventSnippetID``
    the type also carries, which for the NPCs is 27 and names nothing in the
    bundle.
    """
    return _bodies(tree, ACTOR_PREFIX)


def _bodies(tree: Tree, prefix: str) -> list[tuple[int, int, int]]:
    """``(id, first byte, last byte)`` for every behaviour of one kind.

    Worked out once per kind while a facts pass is remembering: it walks the
    whole bundle, and three facts ask for the scenes'.
    """
    root = tree.root_node
    return remembered(("bodies", prefix, root.start_byte, root.end_byte), lambda: _walk_bodies(tree, prefix))


def _walk_bodies(tree: Tree, prefix: str) -> list[tuple[int, int, int]]:
    aliases = {
        alias: int(name.removeprefix(prefix))
        for alias, name in find_module_aliases(tree).items()
        if name.startswith(prefix) and name.removeprefix(prefix).isdigit()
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
