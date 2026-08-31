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

Calls are attributed to a scene by **which scene's prototype they sit inside**,
not by which one is nearest. ``scripts.ActorEvents_*`` also calls ``getActor``,
and an actor behaviour's call is about whichever scene is loaded -- so
attributing by proximity would put one map's furniture on another's.
"""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.locate import find_module_aliases

#: How the bundle names a map's own behaviour.
SCENE_PREFIX = "scripts.SceneEvents_"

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


def _actor_number(node: Node) -> int | None:
    """The literal ``n`` of a ``getActor(n)`` call, or ``None``.

    Only a literal. ``getActor(this._Index)`` names an instance the code works
    out while it runs, and answering it with the text of the expression would put
    a name that is not a number where a number is expected.
    """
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
