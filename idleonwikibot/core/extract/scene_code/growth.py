"""How an actor type grows its own instances: by default, and by the animation it shows."""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.scene_code.common import (
    INIT,
    _actor_bodies,
    _handler,
    _number,
)

GROW_TO = b"growTo"


GET_ANIMATION = b"getAnimation"


SPLIT = b"split"


#: How a behaviour spells one of its own per-instance values.
OWN_VALUE = b"this._"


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
                and nodes.own_text(operator) in ("&&", "||")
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
            if operator is not None and nodes.own_text(operator) in ("==", "===") and (
                OWN_VALUE in (one.text or b"")
            ):
                return True
        stack.extend(one.children)
    return False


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
                and nodes.own_text(operator) == "&&"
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
                    found += nodes.own_text(subject)[1:-1].split(" ")
        # `"fillerzzz" == this.actor.getAnimation()` -- one name on its own.
        if one.type == "binary_expression":
            operator = one.child_by_field_name("operator")
            left = one.child_by_field_name("left")
            right = one.child_by_field_name("right")
            if (
                operator is not None
                and nodes.own_text(operator) == "=="
                and left is not None
                and right is not None
                and GET_ANIMATION in (one.text or b"")
            ):
                for side in (left, right):
                    if side.type == "string":
                        found.append(nodes.own_text(side)[1:-1])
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
                    and nodes.own_text(subject).endswith(".actor")
                ):
                    arguments = nodes.call_arguments(node)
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
                    and nodes.own_text(subject).endswith(".actor")
                ):
                    arguments = nodes.call_arguments(node)
                    if len(arguments) >= 2:
                        across = _number(arguments[0])
                        down = _number(arguments[1])
                        if across is not None and down is not None:
                            found.append((node.start_byte, (across, down)))
        stack.extend(node.children)
    return found
