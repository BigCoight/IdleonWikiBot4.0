"""Items the game's code hands out, where no table says so.

The exported tables answer most of "where does this come from" -- a drop list, a
shop's stock, a quest's reward. What they do not answer is everything the bundle
does in code: the purchasable bundles, the pachinko machine, the event boxes, the
dungeon's own drops. This reads those.

Two calls carry the whole of it. ``_customBlock_GiveItem(item, quantity, ...)``
puts an item straight in the inventory and ``_customBlock_DropSomething(item,
quantity, ...)`` drops one on the ground. Both are found by walking the tree for
the call, never by matching text.

**Three things here are traps rather than findings, and each is refused
deliberately.**

``addNewItem`` is *not* a third call. It sits in ``scripts.ItemDefinitions.make``
beside ``addNewEquip`` and ``addNewConsumable`` -- 1,448 registrations that
declare which items exist. Reading it as a grant sources an item from its own
definition, which is the same mistake as sourcing a card from its artwork.

**An argument the game computes names no item.** A quarter of the drop calls
decide what they drop at run time, and an item read off an expression nobody
evaluated is invented. The one resolvable case is a *family*: ``"Bone" +
<tier>`` says the item is one of the Bone items and says nothing about which.
That is recorded as a :class:`Grant` carrying the prefix and whatever bounds the
expression states, and it is left to the reader with the item list in front of it
to say which members exist. Expanding here would guess.

**The second argument is a quantity except where it is not.** For `TalentBook1`
the game packs a book code into it -- ``DropSomething("TalentBook1", 3635100)``
is one book, not three and a half million -- so that item's quantity is refused
rather than recorded. The code itself is kept apart, as what the argument says
(:mod:`core.extract.packed_codes`): which talent the book is for and the level
it raises the talent's maximum to.
"""

from __future__ import annotations

import bisect
from dataclasses import dataclass

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.packed_codes import packed_code

#: The two calls that hand an item to a player. ``addNewItem`` is deliberately
#: absent: it registers an item's existence, not a way of getting one.
GRANTS = ("_customBlock_GiveItem", "_customBlock_DropSomething")

#: The calls that were looked at and name no item, with what each does instead.
#: Kept because a route that pays nothing is a route nobody need try again, and
#: without this the next reader repeats the search that found them.
#:
#: The sweep that produced it was over *every* call name in the bundle, shortlisted
#: on anything reading like giving, dropping, rewarding, granting or unlocking --
#: not over a guess at three names. Re-run that way when a build renames something.
SEARCHED: tuple[tuple[str, str], ...] = (
    ("addNewItem", "registers that an item exists, beside addNewEquip and addNewConsumable"),
    ("_customBlock_givReward", "gives, but every item it names another route already has"),
    ("_customBlock_giveEXP", "pays experience; its first argument is a number"),
    ("_customBlock_GenerateMonsterDrops", "rolls the drop tables, which are exported already"),
    ("_customBlock_DropOdds", "computes a rate and hands nothing over"),
    ("_customBlock_UnlockHint", "takes a numbered hint id, not an item"),
    ("_customBlock_AddChest", "places the chest actor and does not say what is in it"),
    ("requestLoot", "its only argument is the string `yes`"),
    ("addNewQuest", "names items as what a quest *asks for*, which is a use"),
    ("addNewMonster", "names resource nodes whose ids spell item ids -- Copper, OakTree"),
)

#: Items whose second argument is a packed code rather than a quantity. The game
#: reads it as which talent book to give, so a number recorded from it would read
#: as a stack of millions.
PACKED_QUANTITY = frozenset({"TalentBook1"})

#: The guard that names a purchasable bundle: ``"bun_a" == s[2]``, with the
#: contents inside. The prefix is matched on the string literal in the enclosing
#: condition, so a bundle added next patch is picked up without an edit here.
BUNDLE_PREFIX = "bun_"

#: How many enclosing conditions are searched for a bundle guard. The contents
#: sit one ``else if`` inside the ``SERVER_ITEM_BUNDLE`` branch; anything further
#: out is a different subject and naming it would attribute a grant to a bundle
#: that does not hold it.
BUNDLE_DEPTH = 3

_FUNCTIONS = frozenset(
    {
        "function_expression",
        "arrow_function",
        "function_declaration",
        "method_definition",
        "generator_function_declaration",
    }
)


@dataclass(frozen=True, slots=True)
class Grant:
    """One call in the bundle that hands an item over.

    Either ``item`` names it outright or ``prefix`` names the family it belongs
    to. Both are never set, and a call that names neither is not a grant this
    module reports.
    """

    #: The item, where the call names one literally.
    item: str = ""
    #: The literal head of a computed argument -- ``Bone`` for ``"Bone" + tier``.
    #: The member is chosen when the game runs, so the reader expands this
    #: against the item list rather than guessing a range here.
    prefix: str = ""
    #: Bounds the expression states for the family's suffix, where it states any:
    #: ``Math.min(4, ...)`` and ``randomInt(1, 2)`` both do. ``None`` means the
    #: code says nothing and the item list is the only evidence of the range.
    low: int | None = None
    high: int | None = None
    #: How many the call gives, where the argument is a literal number and the
    #: item is not one whose quantity argument is a packed code.
    quantity: float | None = None
    #: Which call: ``_customBlock_GiveItem`` or ``_customBlock_DropSomething``.
    call: str = ""
    #: The Stencyl script the call is compiled into, e.g. ``scripts.ActorEvents_510``.
    module: str = ""
    #: The handler it sits in, e.g. ``_customEvent_PachiStuff2``. Together with
    #: ``module`` this is the route, and the only thing that makes a mined source
    #: traceable rather than arguable.
    route: str = ""
    #: The purchasable bundle whose guard encloses the call, e.g. ``bun_a``.
    bundle: str = ""
    #: For an item whose second argument is a packed code (``TalentBook1``),
    #: what :class:`~core.extract.packed_codes.PackedCode` reads from it: the
    #: literal head, the literal tail after a chosen talent, the computed
    #: level's range, and whether the talent is chosen when the game runs and
    #: from which of the game's lists. Empty, ``None`` and False for every other
    #: item.
    code: str = ""
    code_tail: str = ""
    code_low: int | None = None
    code_high: int | None = None
    code_chosen: bool = False
    code_chosen_from: str = ""

    @property
    def reference(self) -> str:
        """What identifies this grant's route, for a reader following it back."""
        return self.bundle or f"{self.module}.{self.route}".strip(".")


def _text(node: Node) -> str:
    raw = node.text
    assert raw is not None
    return raw.decode("utf-8", errors="replace")


def _call_name(node: Node) -> str:
    """The property a call invokes, or empty for anything else."""
    function = node.child_by_field_name("function")
    if function is None or function.type != "member_expression":
        return ""
    prop = function.child_by_field_name("property")
    return _text(prop) if prop is not None else ""


def _arguments(node: Node) -> list[Node]:
    holder = node.child_by_field_name("arguments")
    if holder is None:
        return []
    return [child for child in holder.named_children if child.type != "comment"]


def _binding(function: Node) -> str:
    """The name a function is bound under, or empty when it has none."""
    parent = function.parent
    if parent is None:
        return ""
    for field in ("left", "name", "key"):
        if parent.type in ("assignment_expression", "variable_declarator", "pair"):
            named = parent.child_by_field_name(field)
            if named is not None:
                return _text(named)
    named = function.child_by_field_name("name")
    return _text(named) if named is not None else ""


def _route(node: Node) -> str:
    """The innermost named function containing ``node``.

    The bundle's handlers are bound rather than declared, so the name comes from
    the assignment: ``q._customBlock_QuestStarted`` and ``_customEvent_OpenEventBox``
    are both found this way. An anonymous wrapper is stepped through rather than
    reported, because ``<anonymous>`` names no route a reader can follow.
    """
    current = node.parent
    while current is not None:
        if current.type in _FUNCTIONS:
            name = _binding(current)
            if name:
                return name.rsplit(".", 1)[-1]
        current = current.parent
    return ""


def _bundle(node: Node) -> str:
    """The purchasable bundle whose guard encloses this call, or empty.

    The contents of each bundle sit inside ``"bun_x" == s[2]``, so the id is the
    string literal in the nearest enclosing condition. Only the innermost few are
    searched: a guard further out belongs to a different subject, and attributing
    a grant to it would put an item in a bundle that does not hold it.
    """
    current = node.parent
    seen = 0
    while current is not None and seen < BUNDLE_DEPTH:
        if current.type in ("if_statement", "ternary_expression"):
            seen += 1
            condition = current.child_by_field_name("condition")
            if condition is not None:
                found = _bundle_literal(condition)
                if found:
                    return found
        current = current.parent
    return ""


def _bundle_literal(node: Node) -> str:
    """A ``"bun_*"`` string anywhere inside one condition."""
    stack = [node]
    while stack:
        current = stack.pop()
        if current.type == "string":
            text = _text(current).strip("\"'")
            if text.startswith(BUNDLE_PREFIX):
                return text
        stack.extend(current.children)
    return ""


def _leftmost_string(node: Node) -> str:
    """The literal head of a concatenation, or empty when there is none.

    ``"Bone" + tier`` has one and ``"" + h.string(...)`` does not: an empty head
    says the whole argument is computed, and a family called ``""`` would match
    every item in the game.
    """
    current = node
    while current.type == "binary_expression":
        operator = current.child_by_field_name("operator")
        if operator is None or _text(operator) != "+":
            return ""
        left = current.child_by_field_name("left")
        if left is None:
            return ""
        current = left
    if current.type != "string":
        return ""
    return _text(current).strip("\"'")


def _bounds(node: Node) -> tuple[int | None, int | None]:
    """The suffix range an expression states for itself, where it states one.

    Three shapes say something. ``Math.max(1, ...)`` and ``Math.min(4, ...)``
    bound the result outright and ``randomInt(1, 2)`` bounds it at both ends.
    The third is an added constant: ``"EquipmentNametag" + Math.round(22 + x)``
    starts at 22, and reading it as unbounded would source the twenty-two
    nametags below it from a call that cannot reach them.

    Where the code says a bound its word beats the item list's. Returns
    ``(None, None)`` when nothing in the expression says, which leaves the whole
    family to the reader.
    """
    low: int | None = None
    high: int | None = None
    stack = [node]
    while stack:
        current = stack.pop()
        if current.type == "binary_expression":
            base = _added_constant(current)
            if base is not None:
                low = base if low is None else max(low, base)
        if current.type == "call_expression":
            name = _call_name(current)
            arguments = _arguments(current)
            literals = [
                int(_text(one)) for one in arguments if one.type == "number" and _whole(one)
            ]
            if name == "min" and literals:
                high = min(literals) if high is None else min(high, min(literals))
            elif name == "max" and literals:
                low = max(literals) if low is None else max(low, max(literals))
            elif name == "randomInt" and len(literals) == 2:
                low = literals[0] if low is None else max(low, literals[0])
                high = literals[1] if high is None else min(high, literals[1])
        stack.extend(current.children)
    return low, high


def _added_constant(node: Node) -> int | None:
    """The literal an addition starts from, where one side is a whole number.

    Only an addition of a literal to something computed counts. Two literals
    added together is a constant the reader could evaluate, and a subtraction or
    a division says nothing about where the family starts.
    """
    operator = node.child_by_field_name("operator")
    if operator is None or _text(operator) != "+":
        return None
    left = node.child_by_field_name("left")
    right = node.child_by_field_name("right")
    if left is None or right is None:
        return None
    sides = [(left, right), (right, left)]
    for literal, other in sides:
        if literal.type == "number" and _whole(literal) and other.type != "number":
            return int(_text(literal))
    return None


def _whole(node: Node) -> bool:
    text = _text(node)
    return text.isdigit() or (text.startswith("-") and text[1:].isdigit())


def _quantity(item: str, arguments: list[Node]) -> float | None:
    """How many the call gives, or ``None`` where the argument does not say.

    Refused where the argument is computed, and refused for the items whose
    second argument the game uses as a packed code rather than a count.
    """
    if item in PACKED_QUANTITY or len(arguments) < 2 or arguments[1].type != "number":
        return None
    try:
        return float(_text(arguments[1]))
    except ValueError:
        return None


def _modules(tree: Tree) -> tuple[list[int], list[str]]:
    """Where each Stencyl script begins, by the ``__name__`` marker it opens with.

    The minifier renames the module objects on every build, so the script name is
    the only stable way to say which script a byte belongs to.
    """
    marks: list[tuple[int, str]] = []
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "assignment_expression":
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if (
                left is not None
                and right is not None
                and right.type == "string"
                and left.type == "member_expression"
            ):
                prop = left.child_by_field_name("property")
                if prop is not None and _text(prop) == "__name__":
                    marks.append((node.start_byte, _text(right).strip("\"'")))
        stack.extend(node.children)
    marks.sort()
    return [offset for offset, _ in marks], [name for _, name in marks]


def find_grants(tree: Tree) -> list[Grant]:
    """Every call in the bundle that hands an item over.

    A call whose first argument is neither a literal item id nor a family with a
    literal head is left out entirely: it decides what it gives at run time, and
    there is nothing here to record that is not a guess.

    Returns:
        One grant per call, in the order the bundle writes them.
    """
    offsets, names = _modules(tree)
    found: list[Grant] = []
    stack = [tree.root_node]
    while stack:
        node = stack.pop()
        if node.type == "call_expression":
            call = _call_name(node)
            if call in GRANTS:
                grant = _as_grant(node, call, offsets, names)
                if grant is not None:
                    found.append(grant)
        stack.extend(node.children)
    found.sort(key=lambda one: (one.module, one.route, one.item, one.prefix))
    return found


def _as_grant(node: Node, call: str, offsets: list[int], names: list[str]) -> Grant | None:
    arguments = _arguments(node)
    if not arguments:
        return None
    first = arguments[0]
    item = _text(first).strip("\"'") if first.type == "string" else ""
    prefix = "" if item else _leftmost_string(first)
    if not item and not prefix:
        return None
    low, high = _bounds(first) if prefix else (None, None)
    index = bisect.bisect_right(offsets, node.start_byte) - 1
    packed = packed_code(arguments[1], node) if item in PACKED_QUANTITY and len(arguments) > 1 else None
    return Grant(
        item=item,
        prefix=prefix,
        low=low,
        high=high,
        quantity=_quantity(item, arguments),
        call=call,
        module=names[index] if index >= 0 else "",
        route=_route(node),
        bundle=_bundle(node),
        code=packed.head if packed else "",
        code_tail=packed.tail if packed else "",
        code_low=packed.low if packed else None,
        code_high=packed.high if packed else None,
        code_chosen=packed.chosen if packed else False,
        code_chosen_from=packed.chosen_from if packed else "",
    )
