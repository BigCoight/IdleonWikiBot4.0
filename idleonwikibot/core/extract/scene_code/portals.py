"""Which picture a portal shows, settled by the map it stands on and its own portal id."""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import (
    SET_ANIMATION,
    _actor_bodies,
    _number,
    _only_argument,
    _unwrapped,
)

#: The portal type, and the two things its behaviour asks about to settle its
#: colour: which map it stands on and which of that map's portals it is.
PORTAL_TYPE = 47


CURRENT_MAP = b"CurrentMap"


PORTAL_ID = b"_PortalID"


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
                        return nodes.own_text(argument)[1:-1]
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
    spelt = nodes.own_text(operator)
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
