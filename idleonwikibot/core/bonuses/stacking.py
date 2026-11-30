"""How each term of a stat's formula stacks, read from its place in the formula's tree.

A bonus can be added into the stat, be a factor of its own, or be summed with
others into one factor (a *group*) that then multiplies the stat. The kind is
read from the arithmetic around the term, never from its text:

- ``added``: a term of the stat's own sum.
- ``percent``: its own ``1 + x / 100`` factor.
- ``percent group``: summed with others inside one ``1 + (…) / 100`` factor.
- ``multiplier``: a factor of its own, ``x * …``.
- ``multiplier group``: summed with others or a base (``(3 + x) * …``), the sum a factor.
- ``cap`` / ``floor``: an argument of ``min`` / ``max``.
- ``power``: the base or exponent of ``pow``.
- ``gate``: read in a test (``1 == x ? …``, ``2 < x``) or as the index that
  picks an entry (``Breeding[0][3 + x - 1]``): it switches the stat rather
  than scaling it.
- ``stored``: copied into a local, field or entry nothing in the rule reads
  again (Talent Points writes each talent's max level, ``SkillLevelsMAX[n] =
  100 + …``, and never reads it): not part of the stat. Reported only where it
  is the term's sole place.

A factor on the right of a ``/`` divides the stat (``divides``): Gaming Speed's bonuses shorten the
growth time. Rounding (``floor``, ``round``, ``ceil``), parentheses, ``asNumber``, the branches of a
choice, the ``.h`` step of a map read (``DNSM.h.AlchBubbles.h.W6``) and the last value of a comma
sequence are looked through. A term held in a local first (``var e = a + b; return 1 + e / 100``) is
followed to where the local is read, and so is a map entry written through a local bound to a
``DNSM`` field (``t = DNSM.h.TotStatMAP; t.h[e] = i; return DNSM.h.TotStatMAP.h[e]``). A place none
of these describe is ``unclassified``, with the code around it, never guessed.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.bonuses.flow import (
    _field_locals,
    _local,
    _Names,
    _property,
    _pushes,
    _read_index,
    _reads_of,
    _replaced,
    _write_index,
    rescaled_field,
)
from idleonwikibot.core.bonuses.terms import (
    Term,
    _aliases,
    _is_written,
    _table_field,
    term_nodes,
)
from idleonwikibot.core.bonuses.vocabulary import RANGES, ROUNDING, STOPS
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.nodes import walk as walk_tree


@dataclass(frozen=True, slots=True)
class Stacking:
    """How one term stacks in one formula."""

    kind: str
    #: Where several terms are summed into one factor: the sum's place in the
    #: code, the same for every term of the group; "" otherwise.
    group: str = ""
    #: The factor divides the stat rather than multiplying it.
    divides: bool = False
    #: The code around an unclassified term.
    code: str = ""
    #: Where a ``stored`` term's value goes, the way the game names it
    #: (``SkillLevelsMAX[10]``); "" for any other kind.
    into: str = ""


STORE = re.compile(r'(?:\w+\.)*getGameAttribute\("(\w+)"\)')


def store_name(local: str) -> str:
    """A written entry named the way the game does: ``SkillLevelsMAX[10]`` for
    ``a.engine.getGameAttribute("SkillLevelsMAX")[10]``."""
    return STORE.sub(r"\1", local)


def _op(node: Node, source: bytes) -> str:
    found = node.child_by_field_name("operator")
    return text_of(found, source) if found is not None else ""


def _callee(node: Node | None, source: bytes) -> str:
    if node is None or node.type != "call_expression":
        return ""
    found = node.child_by_field_name("function")
    return text_of(found, source).rsplit(".", 1)[-1] if found is not None else ""


def _up(node: Node, source: bytes) -> Node:
    """``node`` widened over what does not change how it stacks."""
    while node.parent is not None:
        parent = node.parent
        if parent.type == "arguments" and _callee(parent.parent, source) in ROUNDING + RANGES:
            node = parent.parent  # type: ignore[assignment]
        elif _transparent(parent, node, source):
            node = parent
        else:
            break
    return node


def _transparent(parent: Node, node: Node, source: bytes) -> bool:
    """Whether ``parent`` passes ``node``'s value on unchanged in how it stacks:
    parentheses, a sign, an index or the ``.h`` step of a map read, a branch of
    a choice, the last value of a comma sequence, ``x|0``."""
    holds = parent.child_by_field_name("object") == node
    if parent.type in ("parenthesized_expression", "unary_expression"):
        return True
    if parent.type == "subscript_expression":
        return holds
    if parent.type == "member_expression":
        return holds and "h" in (_property(parent, source), _property(node, source))
    if parent.type == "ternary_expression":
        return parent.child_by_field_name("condition") != node
    if parent.type == "sequence_expression":
        return parent.named_children[-1] == node
    right = parent.child_by_field_name("right")
    return parent.type == "binary_expression" and _op(parent, source) == "|" \
        and parent.child_by_field_name("left") == node \
        and right is not None and text_of(right, source) == "0"


def _divides(node: Node, source: bytes) -> bool:
    """Whether ``node`` sits, through the formula's arithmetic, on the right of a ``/``."""
    inverted = False
    while node.parent is not None and node.parent.type == "binary_expression"             and _op(node.parent, source) in ("*", "/", "+", "-"):
        if _op(node.parent, source) == "/" and node.parent.child_by_field_name("right") == node:
            inverted = not inverted
        node = _up(node.parent, source)
    return inverted


def _number(node: Node | None) -> bool:
    while node is not None and node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    return node is not None and node.type == "number"


def _sum_top(node: Node, source: bytes) -> Node:
    """The top of the sum ``node`` is an operand of."""
    while node.parent is not None and node.parent.type == "binary_expression" and _op(node.parent, source) in ("+", "-"):
        node = _up(node.parent, source)
    return node


def _leaves(node: Node, source: bytes) -> list[Node]:
    """The operands of a sum, its parentheses and nested sums opened."""
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    if node.type == "binary_expression" and _op(node, source) in ("+", "-"):
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        return [*(_leaves(left, source) if left else []), *(_leaves(right, source) if right else [])]
    return [node]


def _adds_one(node: Node, source: bytes, negated: bool = False) -> bool:
    """Whether the sum ``node`` adds a literal 1 (``1 + x``), not subtracts one
    (``3 + x - 1`` is no factor)."""
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    if node.type == "binary_expression" and _op(node, source) in ("+", "-"):
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        return (left is not None and _adds_one(left, source, negated)) or (
            right is not None and _adds_one(right, source, negated != (_op(node, source) == "-")))
    return not negated and _is_one(node, source)


def _is_one(node: Node, source: bytes) -> bool:
    return _number(node) and text_of(node, source).strip("()") == "1"


class _Walk:
    """One rule's code, its reads indexed, the place of each read worked once; ``total``: see field_stacking."""

    def __init__(self, source: bytes, root: Node, total: str = "") -> None:
        self.source = source
        tables = _aliases(root, source)
        self.names = _Names(tables, _field_locals(root, source, tables),
                            _pushes(root, source, tables))
        self.reads = _read_index(root, source, self.names)
        self.writes = _write_index(root, source, self.names)
        self._places: dict[tuple[int, int], set[Stacking]] = {}
        self.valued = _returns_a_value(root)
        self.total = total

    def place(self, node: Node) -> set[Stacking]:
        key = (node.start_byte, node.end_byte)
        if key not in self._places:
            self._places[key] = set()  # a read reached again while it is worked adds nothing
            self._places[key] = _kinds(node, self)
        return self._places[key]


def _kinds(node: Node, walk: _Walk) -> set[Stacking]:
    source, names = walk.source, walk.names
    child = _up(node, source)
    members = 1
    group = 0
    hundredths = False
    while True:
        parent = child.parent
        if parent is None or parent.type in STOPS:
            return {Stacking("added" if members > 1 else "whole")}
        local = _local(child, source, names)
        if local is not None:
            # Followed to every later read; a plain local only until it is
            # assigned again. A DNSM field is not cut off by its own writes:
            # the rule's code places a field's reset (`X = 0`) ahead of the
            # return that reads it, where the game runs it after. A local
            # copied into a field nothing here reads again is a store, not part
            # of the value, and a local read back into itself adds nothing it
            # has not already said. `s += x` sums x into s.
            if parent.type == "augmented_assignment_expression" and not walk.total:
                members, group = max(members, 2), parent.start_byte
            writes = [] if local.startswith("DNSM.") else walk.writes.get(local, [])
            later = [read for read in _reads_of(walk.reads, local)
                     if read.start_byte > child.end_byte and not _replaced(writes, child.end_byte, read)]
            if not later:
                return {Stacking("stored", into=store_name(local))}
            return {_through(outer, members, group) for read in later for outer in walk.place(read)}
        if parent.type == "binary_expression":
            op = _op(parent, source)
            left, right = parent.child_by_field_name("left"), parent.child_by_field_name("right")
            other = right if left == child else left
            if op in ("+", "-"):
                top = _sum_top(child, source)
                leaves = _leaves(top, source)
                terms = [one for one in leaves if not _number(one)]
                if _adds_one(top, source):
                    inverted = _divides(top, source)
                    kind = "percent" if hundredths else "multiplier"
                    joined = _joined(top, walk)
                    if joined:
                        return {Stacking(f"{kind} group", group=joined, divides=inverted)}
                    if len(terms) > 1 or members > 1:
                        return {Stacking(f"{kind} group", group=f"{top.start_byte if len(terms) > 1 else group}",
                                         divides=inverted)}
                    return {Stacking(kind, divides=inverted)}
                if not (walk.total and rescaled_field(top, source, names, walk.reads, walk.total)):  # a total summed into itself
                    members, group = max(members, len(terms) + any(_number(one) and not _is_one(one, source) for one in leaves)), top.start_byte
                child = top
                continue
            if op == "/" and left == child and right is not None and _number(right):
                hundredths = hundredths or text_of(right, source).strip("()") == "100"
                child = _up(parent, source)
                continue
            if op == "*" and (_number(other) or walk.total and rescaled_field(_up(parent, source), source, names, walk.reads, walk.total)):
                child = _up(parent, source)
                continue
            if op in ("*", "/"):
                inverted = _divides(child, source)
                if members > 1:
                    return {Stacking("multiplier group", group=f"{group}", divides=inverted)}
                return {Stacking("multiplier", divides=inverted)}
            if op in ("==", "!=", "===", "!==", "<", ">", "<=", ">=", "&&", "||"):
                into = _guards_store(parent, child, walk)
                if into:
                    return {Stacking("stored", into=into)}
                return {Stacking("gate")}
            return {Stacking("unclassified", code=text_of(parent, source)[:160])}
        if parent.type == "arguments":
            called = _callee(parent.parent, source)
            into = _reaches_store(parent.parent, walk)                 if called in ("min", "max", "pow") and parent.parent is not None else ""
            if into:
                return {Stacking("stored", into=into)}
            if called == "min":
                return {Stacking("cap")}
            if called == "max":
                return {Stacking("floor")}
            if called == "pow":
                return {Stacking("power")}
        if parent.type == "ternary_expression" or (
                parent.type == "subscript_expression" and parent.child_by_field_name("index") == child):
            return {Stacking("gate")}
        return {Stacking("unclassified", code=text_of(parent, source)[:160])}


def _guards_store(test: Node, term: Node, walk: _Walk) -> str:
    """Whether ``test`` only decides whether a store of ``term`` happens:
    ``0 < x && (SkillLevelsMAX[658] = x)``, the test of an ``&&`` whose right
    side stores the same term in something nothing later reads. Returns the
    entry stored into; "" otherwise."""
    source = walk.source
    outer = test.parent
    if outer is None or outer.type != "binary_expression" or _op(outer, source) != "&&"             or outer.child_by_field_name("left") != test:
        return ""
    action = outer.child_by_field_name("right")
    while action is not None and action.type == "parenthesized_expression" and action.named_children:
        action = action.named_children[0]
    if action is None or action.type != "assignment_expression":
        return ""
    value = action.child_by_field_name("right")
    if value is None or text_of(term, source) not in text_of(value, source):
        return ""
    return _stores_only(value, walk)


def _returns_a_value(root: Node) -> bool:
    """Whether the rule's function returns something other than a constant: a
    rule that returns ``1`` (or nothing) sets values, and what it stores is its
    effect, not a side effect of computing a stat."""
    found = [node for node in walk_tree(root) if node.type == "return_statement"]
    if not found:
        return False
    value = found[-1].named_children[0] if found[-1].named_children else None
    return value is not None and not _number(value)


def _returned(node: Node) -> bool:
    """Whether ``node`` is part of the expression the rule returns: a store there
    is the rule's effect (a rule that sets and returns nothing), not a side
    effect of computing a value."""
    while node.parent is not None and node.parent.type not in ("statement_block", "program"):
        if node.parent.type == "return_statement":
            return True
        node = node.parent
    return False


def _stores_only(value: Node, walk: _Walk) -> str:
    """The entry the assignment whose value is ``value`` writes, where nothing
    reads it after; "" otherwise."""
    source = walk.source
    local = _local(value, source, walk.names)
    if local is None or value.parent is None or _returned(value) or not walk.valued:
        return ""
    end = value.parent.end_byte
    writes = [] if local.startswith("DNSM.") else walk.writes.get(local, [])
    if any(read.start_byte >= end and not _replaced(writes, end, read)
           for read in _reads_of(walk.reads, local)):
        return ""
    return store_name(local)


def _reaches_store(call: Node, walk: _Walk) -> str:
    """Whether the value of ``call`` (a ``min``, ``max`` or ``pow``) only goes
    to a local, field or entry that nothing later reads: the talent max-level
    writes are ``SkillLevelsMAX[n] = Math.max(100 + Math.min(talent, level), SkillLevelsMAX[n])``,
    where the entry is read only by its own write. The call is followed up
    through sums, parentheses and the arguments of other ``min`` / ``max`` /
    ``pow`` calls to the assignment it is the value of. Returns the entry
    stored into; "" otherwise."""
    source = walk.source
    node = call
    while True:
        node = _up(node, source)
        if _local(node, source, walk.names) is not None:
            return _stores_only(node, walk)
        parent = node.parent
        if parent is None or parent.type in STOPS:
            return ""
        if parent.type in ("binary_expression", "parenthesized_expression"):
            node = parent
        elif parent.type == "arguments" and _callee(parent.parent, source) in ("min", "max", "pow")                 and parent.parent is not None:
            node = parent.parent
        else:
            return ""


def _joined(factor: Node, walk: _Walk, seen: frozenset[str] = frozenset()) -> str:
    """Where a factor kept in a local is summed with other terms when it is read
    back (``s = 1 + a/100; t.h.X = s; s = t.h.X + b/100``): that sum's place; ""
    otherwise. A read that is copied whole into another local is followed."""
    local = _local(_up(factor, walk.source), walk.source, walk.names)
    if local is None or local in seen:
        return ""
    for read in walk.reads.get(local, []):
        if read.start_byte <= factor.end_byte:
            continue
        widened = _up(read, walk.source)
        top = _sum_top(widened, walk.source)
        if top != widened and len([one for one in _leaves(top, walk.source) if not _number(one)]) > 1:
            return f"{top.start_byte}"
        if top == widened:
            found = _joined(read, walk, seen | {local})
            if found:
                return found
    return ""


def _through(outer: Stacking, members: int, group: int) -> Stacking:
    """A term read through a local: its place in the local's own sum, then the local's."""
    if members == 1:
        return outer
    if outer.kind in ("percent", "percent group"):
        return Stacking("percent group", group=outer.group or f"{group}", divides=outer.divides)
    if outer.kind in ("multiplier", "multiplier group"):
        return Stacking("multiplier group", group=outer.group or f"{group}", divides=outer.divides)
    return outer


def term_stacking(code: str) -> dict[Term, set[Stacking]]:
    """How each term of one rule's code stacks, every place it is read.

    A term that is the rule's whole value (``whole``) is reported as
    ``added``: the stat is that term. A term none of whose places could be
    worked out is ``unclassified``, with its code.
    """
    source = code.encode()
    root = parse(source).root_node
    walk = _Walk(source, root)
    found: dict[Term, set[Stacking]] = {}
    for term, node in term_nodes(root, source):
        places = _kinds(node, walk) or {Stacking("unclassified", code=text_of(node.parent or node, source)[:160])}
        for one in places:
            found.setdefault(term, set()).add(Stacking("added") if one.kind == "whole" else one)
    for places in found.values():
        if any(one.kind != "stored" for one in places):
            places.difference_update({one for one in places if one.kind == "stored"})
    return found


def field_stacking(code: str, field: str) -> set[Stacking]:
    """How the rule reads the ``DNSM`` field ``field`` into its value, every place: for a
    total the game builds before the rule runs (``TotalStatsDN``, which the equipment loop
    sums), reset by the rule and so read back as no term. A sum or product the rule writes
    back into the total is looked through: the rows it sums stay added."""
    source = code.encode()
    root = parse(source).root_node
    walk = _Walk(source, root, total=field)
    found: set[Stacking] = set()
    for node in walk_tree(root):
        hit = _table_field(node, source, walk.names.tables)
        if hit is not None and hit[0] == field and not _is_written(node):
            found |= {Stacking("added") if one.kind == "whole" else one for one in walk.place(node)}
    return found
