"""Which picture each placed actor shows (`setAnimation`), and which terrain the map is drawn on (`Platforms`)."""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import (
    GET_ATTRIBUTE,
    SET_ANIMATION,
    _actor_number,
    _only_argument,
    _scene_bodies,
)

#: The attribute holding the map's terrain, and the slot of it the drawing
#: reads. Slot 0 is written beside it and is not what names a picture.
#:
#: The ``Backgrounds`` actor turns that number into ``Plat<n>.png``. The game
#: also ships a ``PlatE<n>`` for an event and a ``Plat144_<x>`` for one map with
#: a variant, and neither is what a map is normally drawn on.
PLATFORMS = '"Platforms"'


PLATFORM_SLOT = 1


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
    if index is None or index.type != "number" or nodes.own_text(index) != str(PLATFORM_SLOT):
        return None
    subject = left.child_by_field_name("object")
    if subject is None or subject.type != "call_expression":
        return None
    if _attribute_named(subject) != PLATFORMS:
        return None
    text = nodes.own_text(right)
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
    return None if argument is None or argument.type != "string" else nodes.own_text(argument)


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
    return node.start_byte, instance, nodes.own_text(argument)[1:-1]
