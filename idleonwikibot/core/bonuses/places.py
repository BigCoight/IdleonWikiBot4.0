"""Where a stat's terms count, and against what, read from the guards around them.

A formula can set its stat differently in some places. Inside a dungeon Drop
Rate is ``1+(LUK+DungeonStat("DropRarity"))/100``; in The Cove it is
``Holes2("Cglunko_DR")``, the Cove's own upgrades; Kill Per Kill adds one
bonus per world. **The place is read from the code around each term, never
from a description.**

A term is *guarded* by the left of an ``&&`` it sits right of, the test of a
``?:`` it sits in a branch of (negated on the else side), and the test of an
``if``. A test is split on ``&&`` (on ``||`` where negated); a part that cannot
be split is not read. The guards read:

======== ===================================================================
dungeon  ``Dungon()`` against -1 (``!=``: in a dungeon; ``==``: outside one),
         or against a dungeon's number.
map      ``getGameAttribute("CurrentMap") == N``.
maps     bounds on ``CurrentMap`` (``100 <= map``, ``map < 150``), joined
         into one range of map numbers.
cavern   ``getGameAttribute("Holes")[0][player] == N``, the cavern the player
         is in (with map 216, The Hole).
target   the monster hit: its ``SpecialType`` holding ``"a"`` (``boss``),
         ``_IsWorshipMob`` set (``worship``), its ``_MonsterType`` holding
         ``"BugNest"`` (``bug nest``).
======== ===================================================================

Any other guard says nothing about a place and is not read: a term under it
counts wherever the stat does.

**A place replaces the stat or adds to it.** It replaces where code under it
writes a field without reading it, and the same field, written outside every
place, carries terms of the formula: Drop Rate's ``TotStatMAP[e]`` holds every
bonus, and The Cove overwrites it. It adds otherwise: each world's Kill Per
Kill branch overwrites ``KpKDumm``, whose only other value is 0.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from tree_sitter import Node

from idleonwikibot.core.bonuses.terms import Term, term_nodes
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.repos.overrides import load

#: Comparisons a guard is made of, and each one's negation and mirror.
_NEGATED = {"==": "!=", "!=": "==", "===": "!==", "!==": "===",
            "<": ">=", ">=": "<", ">": "<=", "<=": ">"}
_MIRRORED = {"==": "==", "!=": "!=", "===": "===", "!==": "!==",
             "<": ">", ">": "<", "<=": ">=", ">=": "<="}

#: The map the Caverns are on. A cavern guard implies it.
HOLE_MAP = 216

#: Calls a guard reads to name a place; they are not bonuses of the stat.
GUARD_CALLS = frozenset({"Dungon"})


@dataclass(frozen=True, slots=True, order=True)
class Place:
    """Where a guarded term counts.

    ``kind`` is ``dungeon``, ``cavern``, ``map`` or ``maps``. ``start`` is the
    dungeon's number (None: any dungeon), the cavern's index, the map's number,
    or the first map of the range; ``end`` is one past the last map of a range.
    """

    kind: str
    start: int | None = None
    end: int | None = None

    def __str__(self) -> str:
        if self.kind == "maps":
            return f"maps {self.start}-{self.end}"
        return self.kind if self.start is None else f"{self.kind} {self.start}"


@dataclass(frozen=True, slots=True)
class Atom:
    """One comparison of a guard: what it reads, the comparison, the number."""

    subject: str
    op: str
    value: int


@dataclass
class RulePlaces:
    """The places of one rule's terms, and whether each place replaces the stat."""

    #: Each term's places, one per distinct place it is read in; None is
    #: wherever the stat counts.
    terms: dict[Term, list[Place | None]] = field(default_factory=dict)
    #: The monsters a term counts against, where a guard says.
    targets: dict[Term, str] = field(default_factory=dict)
    #: Every place the rule names, True where it replaces the stat.
    replaces: dict[Place, bool] = field(default_factory=dict)
    #: The number a place sets the stat to, where it sets a number
    #: (Critical Chance is 10 in The Royal Castle).
    fixed: dict[Place, float] = field(default_factory=dict)


def _unwrap(node: Node) -> Node:
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    if node.type == "sequence_expression" and node.named_children:
        return _unwrap(node.named_children[-1])
    return node


def _operator(node: Node, source: bytes) -> str | None:
    op = node.child_by_field_name("operator")
    return text_of(op, source) if op is not None else None


def _number(node: Node, source: bytes) -> int | None:
    node = _unwrap(node)
    if node.type == "unary_expression" and _operator(node, source) == "-":
        inner = _number(node.named_children[0], source)
        return None if inner is None else -inner
    if node.type != "number":
        return None
    try:
        value = float(text_of(node, source))
    except ValueError:
        return None
    return int(value) if value.is_integer() else None


def _called(node: Node, source: bytes) -> tuple[str, list[Node]] | None:
    """A call's function name (its last property) and its arguments."""
    if node.type != "call_expression":
        return None
    function = node.child_by_field_name("function")
    arguments = node.child_by_field_name("arguments")
    if function is None or arguments is None:
        return None
    name = function.child_by_field_name("property") if function.type == "member_expression" else function
    if name is None:
        return None
    return text_of(name, source), list(arguments.named_children)


def _attribute_call(node: Node, source: bytes, wanted: str) -> bool:
    """``getGameAttribute("<wanted>")``."""
    called = _called(_unwrap(node), source)
    if called is None or called[0] != "getGameAttribute" or len(called[1]) != 1:
        return False
    argument = called[1][0]
    return argument.type == "string" and text_of(argument, source).strip("\"'") == wanted


def _properties(node: Node, source: bytes) -> set[str]:
    found: set[str] = set()
    stack = [node]
    while stack:
        one = stack.pop()
        if one.type == "property_identifier":
            found.add(text_of(one, source))
        stack.extend(one.children)
    return found


def _subject(node: Node, source: bytes) -> str | None:
    """What one side of a comparison reads, where it names a place or a target."""
    node = _unwrap(node)
    called = _called(node, source)
    if called is not None:
        name, arguments = called
        if name == "_customBlock_Dungon" and not arguments:
            return "dungeon"
        if _attribute_call(node, source, "CurrentMap"):
            return "map"
        if name == "indexOf" and len(arguments) == 1 and arguments[0].type == "string":
            searched = text_of(arguments[0], source).strip("\"'")
            inside = _properties(node.child_by_field_name("function") or node, source)
            if searched == "a" and "SpecialType" in inside:
                return "boss"
            if searched == "BugNest" and "_MonsterType" in inside:
                return "bug nest"
        return None
    if node.type == "member_expression":
        prop = node.child_by_field_name("property")
        if prop is not None and text_of(prop, source) == "_IsWorshipMob":
            return "worship"
    if node.type == "subscript_expression":
        inner = node.child_by_field_name("object")
        if inner is not None and inner.type == "subscript_expression":
            index = inner.child_by_field_name("index")
            base = inner.child_by_field_name("object")
            if (index is not None and _number(index, source) == 0 and base is not None
                    and _attribute_call(base, source, "Holes")):
                return "cavern"
    return None


def _atoms(node: Node, source: bytes, negated: bool) -> list[Atom]:
    """The comparisons a test is the conjunction of, as far as they can be read."""
    node = _unwrap(node)
    op = _operator(node, source)
    if node.type == "unary_expression" and op == "!":
        return _atoms(node.named_children[0], source, not negated)
    if node.type != "binary_expression" or op is None:
        return []
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    if left is None or right is None:
        return []
    if (op == "&&" and not negated) or (op == "||" and negated):
        return _atoms(left, source, negated) + _atoms(right, source, negated)
    if op not in _NEGATED:
        return []
    subject, value = _subject(left, source), _number(right, source)
    if subject is None or value is None:
        subject, value, op = _subject(right, source), _number(left, source), _MIRRORED[op]
    if subject is None or value is None:
        return []
    op = op.replace("===", "==").replace("!==", "!=")
    if negated:
        op = _NEGATED[op]
    return [Atom(subject, op, value)]


def _guards(node: Node, source: bytes) -> list[Atom]:
    """Every comparison that must hold for ``node`` to be evaluated."""
    found: list[Atom] = []
    child, parent = node, node.parent
    while parent is not None:
        if parent.type == "binary_expression" and _operator(parent, source) == "&&":
            if parent.child_by_field_name("right") == child:
                left = parent.child_by_field_name("left")
                if left is not None:
                    found += _atoms(left, source, False)
        elif parent.type == "ternary_expression":
            test = parent.child_by_field_name("condition")
            if test is not None and child == parent.child_by_field_name("consequence"):
                found += _atoms(test, source, False)
            elif test is not None and child == parent.child_by_field_name("alternative"):
                found += _atoms(test, source, True)
        elif parent.type == "if_statement":
            test = parent.child_by_field_name("condition")
            if test is not None and child != test:
                found += _atoms(test, source, child != parent.child_by_field_name("consequence"))
        child, parent = parent, parent.parent
    return found


def place_of(atoms: list[Atom]) -> tuple[Place | None, str | None]:
    """The place and the target a term's guards name; None where they name none."""
    cavern = map_number = dungeon = None
    low = high = None
    in_dungeon = False
    target = None
    for atom in atoms:
        if atom.subject == "cavern" and atom.op == "==":
            cavern = atom.value
        elif atom.subject == "map":
            if atom.op == "==":
                map_number = atom.value
            elif atom.op in (">=", ">"):
                bound = atom.value + (atom.op == ">")
                low = bound if low is None else max(low, bound)
            elif atom.op in ("<", "<="):
                bound = atom.value + (atom.op == "<=")
                high = bound if high is None else min(high, bound)
        elif atom.subject == "dungeon":
            if atom.op == "!=" and atom.value == -1:
                in_dungeon = True
            elif atom.op == "==" and atom.value != -1:
                in_dungeon, dungeon = True, atom.value
        elif atom.subject in ("boss", "bug nest") and (
                (atom.op == "!=" and atom.value == -1) or (atom.op == ">=" and atom.value == 0)) or atom.subject == "worship" and (
                (atom.op == "==" and atom.value == 1) or (atom.op == "!=" and atom.value == 0)):
            target = atom.subject
    if cavern is not None:
        return Place("cavern", cavern), target
    if map_number is not None:
        return Place("map", map_number), target
    if low is not None or high is not None:
        return Place("maps", low or 0, high), target
    if in_dungeon:
        return Place("dungeon", dungeon), target
    return None, target


_DNSM = re.compile(r'[\w$.]*getGameAttribute\("(?:DNSM|DummyNumbersStatManager)"\)')


def _normal(text: str) -> str:
    """Code text with the totals table's two names as one, and no ``.h``."""
    text = _DNSM.sub("DNSM", text)
    return re.sub(r"\s+", "", text.replace(".h.", ".").replace(".h[", "["))


def _carries_terms(node: Node, source: bytes) -> bool:
    return any(True for _ in term_nodes(node, source))


def _literal_number(node: Node, source: bytes) -> float | None:
    node = _unwrap(node)
    if node.type != "number":
        return None
    try:
        return float(text_of(node, source))
    except ValueError:
        return None


def _whole(node: Node) -> bool:
    """The expression is the formula's value or a statement of its own, not a
    part of a sum or of a call."""
    child, parent = node, node.parent
    while parent is not None:
        if parent.type in ("return_statement", "expression_statement"):
            return True
        if parent.type == "ternary_expression" and child != parent.child_by_field_name("condition"):
            child, parent = parent, parent.parent
            continue
        if parent.type not in ("parenthesized_expression", "sequence_expression"):
            return False
        child, parent = parent, parent.parent
    return False


def rule_places(code: str) -> RulePlaces:
    """The places and targets of one rule's terms, and which places replace it."""
    source = code.encode()
    root = parse(source).root_node
    found = RulePlaces()
    for term, node in term_nodes(root, source):
        if term.kind == "save" or term.name in GUARD_CALLS:
            continue
        place, target = place_of(_guards(node, source))
        places = found.terms.setdefault(term, [])
        if place not in places:
            places.append(place)
        if target is not None:
            found.targets[term] = target
        if place is not None:
            found.replaces.setdefault(place, False)
    # Each local's assignments in source order, to read `t.h[e]=i` as the field
    # `t` was bound to and the value `i` was given.
    bound: dict[str, list[tuple[int, Node]]] = {}
    writes: list[tuple[Node, str, Node]] = []
    stack = [root]
    assignments: list[Node] = []
    returns: list[Node] = []
    ternaries: list[Node] = []
    while stack:
        one = stack.pop()
        if one.type == "assignment_expression":
            assignments.append(one)
        elif one.type == "variable_declarator":
            name, value = one.child_by_field_name("name"), one.child_by_field_name("value")
            if name is not None and value is not None and name.type == "identifier":
                bound.setdefault(text_of(name, source), []).append((one.start_byte, value))
        elif one.type == "return_statement":
            returns.append(one)
        elif one.type == "ternary_expression":
            ternaries.append(one)
        stack.extend(reversed(one.children))
    for one in assignments:
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        if left is not None and right is not None and left.type == "identifier":
            bound.setdefault(text_of(left, source), []).append((one.start_byte, right))
    for list_of in bound.values():
        list_of.sort(key=lambda pair: pair[0])

    def resolved(node: Node, at: int) -> tuple[str, Node]:
        if node.type == "identifier":
            earlier = [right for start, right in bound.get(text_of(node, source), []) if start < at]
            if earlier:
                return _normal(text_of(earlier[-1], source)), earlier[-1]
        return _normal(text_of(node, source)), node

    for one in assignments:
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        if left is None or right is None or left.type not in ("member_expression", "subscript_expression"):
            continue
        root_object = left
        while root_object.type in ("member_expression", "subscript_expression"):
            inner = root_object.child_by_field_name("object")
            if inner is None:
                break
            root_object = inner
        head, _ = resolved(root_object, one.start_byte) if root_object.type == "identifier" else ("", root_object)
        tail = _normal(text_of(left, source))
        if root_object.type == "identifier" and head:
            tail = head + tail[len(text_of(root_object, source)):]
        _, value = resolved(right, one.start_byte)
        writes.append((one, tail, value))
    # A return under a place ends the formula there: the rest never counts.
    for one in returns:
        place, _ = place_of(_guards(one, source))
        if place is not None:
            found.replaces[place] = True
            number = _literal_number(one.named_children[0], source) if one.named_children else None
            if number is not None:
                found.fixed[place] = number
    # A `?:` that is the whole value picks one side: a place on one side
    # replaces the other side's terms where those count everywhere.
    for one in ternaries:
        if not _whole(one):
            continue
        sides = (one.child_by_field_name("consequence"), one.child_by_field_name("alternative"))
        if sides[0] is None or sides[1] is None:
            continue
        for side, other in ((sides[0], sides[1]), (sides[1], sides[0])):
            place, _ = place_of(_guards(side, source))
            if place is None or place_of(_guards(one, source))[0] == place:
                continue
            if any(term.kind != "save" and term.name not in GUARD_CALLS
                   and place_of(_guards(node, source))[0] is None
                   for term, node in term_nodes(other, source)):
                found.replaces[place] = True
    # A field written under a place, without reading it, where the same field
    # written outside every place carries terms.
    by_field: dict[str, list[tuple[Place | None, bool, bool, Node]]] = {}
    for one, target_field, value in writes:
        place, _ = place_of(_guards(one, source))
        reads_itself = target_field in _normal(text_of(value, source))
        by_field.setdefault(target_field, []).append(
            (place, reads_itself, _carries_terms(value, source), value))
    for written in by_field.values():
        if not any(place is None and carries for place, _, carries, _ in written):
            continue
        for place, reads_itself, _, value in written:
            if place is not None and not reads_itself:
                found.replaces[place] = True
                number = _literal_number(value, source)
                if number is not None:
                    found.fixed[place] = number
    return found


def cavern_names() -> dict[int, str]:
    """``cavern index -> its name``, from ``[[cavern]]`` in ``bonus_terms.toml``.

    Raises:
        ValueError: If an entry has no evidence. The game holds no list of
            cavern names; each name rests on the code or text that shows it.
    """
    names: dict[int, str] = {}
    for entry in load("bonus_terms").get("cavern", []):
        if not entry.get("evidence"):
            raise ValueError(f"bonus_terms cavern {entry}: needs evidence")
        names[int(entry["index"])] = str(entry["name"])
    return names
