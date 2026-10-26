"""The parallax picture the static-background actor hangs behind each map group."""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import PUSH, _actor_bodies

#: The actor type whose behaviour hangs a map's parallax picture, and the
#: two lists it builds the map groups in. Its own sprite is two pixels
#: square: like `Backgrounds`, it is something to hang a picture on.
STATIC_BACKGROUND = 81


HOLDER = "_DummyList"


GROUPS = "_AllMapsForAnimationX"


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
                    arguments = nodes.call_arguments(node)
                    value = None
                    if len(arguments) == 1 and arguments[0].type == "number":
                        text = nodes.own_text(arguments[0])
                        value = int(text) if text.isdigit() else None
                    found.append((node.start_byte, nodes.own_text(subject), value))
        stack.extend(node.children)
    return found
