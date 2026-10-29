"""What every reader of a map's behaviour shares: how the bundle names a scene's and an actor's behaviour, the walk over their bodies, and the small node readers."""

from __future__ import annotations

from tree_sitter import Node, Tree

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.code_literals import matched_quietly
from idleonwikibot.core.extract.facts import Memo
from idleonwikibot.core.extract.locate import find_module_aliases

#: How the bundle names a map's own behaviour.
SCENE_PREFIX = "scripts.SceneEvents_"


#: How it names an actor type's own behaviour. The number is the **actor type's
#: id**, so `scripts.ActorEvents_83` belongs to the type `resources.mbs` calls
#: `NPCs`.
ACTOR_PREFIX = "scripts.ActorEvents_"


#: The handler that runs once as the map loads. Everything else is animation.
INIT = "init"


#: The calls this looks for, compared as bytes because the walk visits every
#: node of a 25 MB bundle.
GET_ACTOR = b"getActor"


SET_ANIMATION = b"setAnimation"


PUSH = b"push"


GET_ATTRIBUTE = b"getGameAttribute"


PROTOTYPE = b"prototype"


#: ``<identifier>.prototype = ...``.
PROTOTYPES = (
    "(assignment_expression left: (member_expression object: (identifier) @owner"
    ' property: (property_identifier) @name) (#eq? @name "prototype")) @set'
)


def _unwrapped(node: Node) -> Node:
    """Past any brackets the minifier put around a branch."""
    while node.type == "parenthesized_expression":
        inner = next((one for one in node.named_children), None)
        if inner is None:
            break
        node = inner
    return node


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
            if operator is not None and nodes.own_text(operator) in ("&&", "||"):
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
                text = nodes.own_text(key).strip('"')
                if text == INIT or text.startswith("_"):
                    found = text
        up = up.parent
    return found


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
        return float(nodes.own_text(node))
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


#: Each kind's behaviours, by the kind and the tree's span.
_BODIES: Memo[list[tuple[int, int, int]]] = Memo()


def _bodies(tree: Tree, prefix: str) -> list[tuple[int, int, int]]:
    """``(id, first byte, last byte)`` for every behaviour of one kind.

    Worked out once per kind while a facts pass is remembering: it walks the
    whole bundle, and three facts ask for the scenes'.
    """
    root = tree.root_node
    return _BODIES.remembered(("bodies", prefix, root.start_byte, root.end_byte), lambda: _walk_bodies(tree, prefix))


def _walk_bodies(tree: Tree, prefix: str) -> list[tuple[int, int, int]]:
    aliases = {
        alias: int(name.removeprefix(prefix))
        for alias, name in find_module_aliases(tree).items()
        if name.startswith(prefix) and name.removeprefix(prefix).isdigit()
    }
    found = [
        (aliases[nodes.own_text(one["owner"])], one["set"].start_byte, one["set"].end_byte)
        for one in matched_quietly(tree.root_node, PROTOTYPES)
        if nodes.own_text(one["owner"]) in aliases
    ]
    return sorted(found)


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
    text = nodes.own_text(argument)
    return int(text) if text.isdigit() else None


def _only_argument(node: Node) -> Node | None:
    """The single argument of a call, or ``None`` where it takes another number."""
    arguments = node.child_by_field_name("arguments")
    if arguments is None:
        return None
    named = [child for child in arguments.named_children if child.type != "comment"]
    return named[0] if len(named) == 1 else None
