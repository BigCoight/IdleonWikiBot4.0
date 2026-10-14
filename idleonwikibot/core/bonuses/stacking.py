"""How each term of a stat's formula stacks, read from its place in the formula's tree.

A bonus can be added into the stat, be a factor of its own, or be summed with
others into one factor (a *group*) that then multiplies the stat. The kind is
read from the arithmetic around the term, never from its text:

- ``added``: a term of the stat's own sum.
- ``percent``: its own ``1 + x / 100`` factor.
- ``percent group``: summed with others inside one ``1 + (…) / 100`` factor.
- ``multiplier``: a factor of its own, ``x * …``.
- ``multiplier group``: summed with others, the sum then a factor.
- ``cap`` / ``floor``: an argument of ``min`` / ``max``.
- ``power``: the base or exponent of ``pow``.
- ``gate``: read in a test (``1 == x ? …``, ``2 < x``): it switches the stat
  rather than scaling it.
- ``stored``: copied into a local, field or entry nothing in the rule reads
  again (Talent Points writes each talent's max level, ``SkillLevelsMAX[n] =
  100 + …``, and never reads it): not part of the stat. Reported only where it
  is the term's sole place.

A factor on the right of a ``/`` divides the stat instead (``divides``): Gaming
Speed's bonuses shorten the growth time. Rounding (``floor``, ``round``,
``ceil``), parentheses, ``asNumber``, the branches of a choice, the ``.h`` step
of a map read (``DNSM.h.AlchBubbles.h.W6``) and the last value of a comma
sequence are looked through. A term held in a local first
(``var e = a + b; return 1 + e / 100``) is followed to where the local is read,
and so is a map entry written through a local bound to a ``DNSM`` field
(``t = DNSM.h.TotStatMAP; t.h[e] = i; return DNSM.h.TotStatMAP.h[e]``). A place
none of these describe is ``unclassified``, with the code around it, never
guessed.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.bonuses.terms import (
    Term,
    _aliases,
    _table_field,
    _walk,
    term_nodes,
)
from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.locate import parse

#: Calls that change a value's rounding, not how it stacks.
ROUNDING = ("floor", "round", "ceil", "asNumber")
#: Calls whose result moves with each argument: a roll between two bounds.
RANGES = ("randomInt",)
#: Where a walk stops: the statement that holds the expression.
STOPS = ("statement_block", "program", "function_expression", "function_declaration",
         "expression_statement", "return_statement")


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


def _property(node: Node, source: bytes) -> str:
    """The field a member read names (``h`` in ``x.h``); "" for anything else."""
    found = node.child_by_field_name("property") if node.type == "member_expression" else None
    return text_of(found, source) if found is not None else ""


def _divides(node: Node, source: bytes) -> bool:
    """Whether ``node`` sits, through the formula's arithmetic, on the right of a ``/``."""
    inverted = False
    while node.parent is not None and node.parent.type == "binary_expression"             and _op(node.parent, source) in ("*", "/", "+", "-"):
        if _op(node.parent, source) == "/" and node.parent.child_by_field_name("right") == node:
            inverted = not inverted
        node = _up(node.parent, source)
    return inverted


@dataclass(frozen=True, slots=True)
class _Names:
    """The locals a rule binds to the ``DNSM`` table, and those bound to one of its fields."""

    tables: frozenset[str]
    #: local -> each assignment of it: where it ends, the part of the rule it
    #: runs in only on some paths (None: always), and the ``DNSM`` field it
    #: assigns ("" for any other value).
    fields: Mapping[str, list[tuple[int, tuple[int, int] | None, str]]]
    #: The span of each value pushed onto a ``DNSM`` list -> the entry it
    #: becomes, by its order among that list's pushes (``DNSM.F[0]``, ...).
    pushes: Mapping[tuple[int, int], str]


def _field_locals(root: Node, source: bytes,
                  tables: frozenset[str]) -> dict[str, list[tuple[int, tuple[int, int] | None, str]]]:
    """Each local's assignments, in order: where each ends, the part of the rule
    it runs in only on some paths, and the ``DNSM`` field it assigns ("" for
    any other value)."""
    held: dict[str, list[tuple[int, tuple[int, int] | None, str]]] = {}
    for node in _walk(root):
        if node.type == "variable_declarator":
            target, value = node.child_by_field_name("name"), node.child_by_field_name("value")
        elif node.type == "assignment_expression":
            target, value = node.child_by_field_name("left"), node.child_by_field_name("right")
        else:
            continue
        if target is None or value is None or target.type != "identifier":
            continue
        field = _table_field(value, source, tables)
        held.setdefault(text_of(target, source), []).append(
            (node.end_byte, _branch(node), field[0] if field is not None else ""))
    return {local: sorted(writes) for local, writes in held.items()}


def _held(writes: list[tuple[int, tuple[int, int] | None, str]], at: Node) -> str | None:
    """The ``DNSM`` field a local holds where ``at`` reads it: the field its last
    assignment before ``at`` on ``at``'s path gave it, or, where no assignment
    always runs before it (one per branch of a test), the field every earlier
    assignment gives; None where that is not one field."""
    before = [one for one in writes if one[0] <= at.start_byte]
    on_path = [one for one in before if one[1] is None or one[1][0] <= at.start_byte < one[1][1]]
    if on_path:
        return on_path[-1][2] or None
    fields = {one[2] for one in before}
    return next(iter(fields)) if len(fields) == 1 and "" not in fields else None


def _pushes(root: Node, source: bytes, tables: frozenset[str]) -> dict[tuple[int, int], str]:
    """Each value pushed onto a ``DNSM`` list, by its span, named as the entry it
    becomes: the n-th push of a list is its entry n. Where a list's pushes do
    not all run on the same paths (Talent Points pushes tab 4 in one branch of
    a test or the other), which entry a value becomes would be guessed, so each
    is named as the whole list."""
    found: dict[str, list[Node]] = {}
    for node in _walk(root):
        function = node.child_by_field_name("function") if node.type == "call_expression" else None
        arguments = node.child_by_field_name("arguments")
        if function is None or arguments is None or _property(function, source) != "push" \
                or len(arguments.named_children) != 1:
            continue
        holder = function.child_by_field_name("object")
        listed = _table_field(holder, source, tables) if holder is not None else None
        if listed is not None:
            found.setdefault(listed[0], []).append(arguments.named_children[0])
    out: dict[tuple[int, int], str] = {}
    for field, values in found.items():
        numbered = len({_branch(one) for one in values}) == 1
        for at, value in enumerate(sorted(values, key=lambda one: one.start_byte)):
            out[(value.start_byte, value.end_byte)] = f"DNSM.{field}[{at}]" if numbered else f"DNSM.{field}"
    return out


#: What a rule's own code runs inside: past it, nothing is conditional.
FUNCTIONS = ("function_expression", "function_declaration", "program")
#: Statements whose body may run any number of times, or none.
LOOPS = ("for_statement", "for_in_statement", "while_statement", "do_statement")


def _branch(node: Node) -> tuple[int, int] | None:
    """The span of the innermost part of the rule ``node`` runs in only on some
    paths (a branch of a test, the right side of ``&&`` / ``||``, a loop's body
    or step; a loop's start always runs); None where it always runs."""
    while node.parent is not None and node.parent.type not in FUNCTIONS:
        parent = node.parent
        operator = parent.child_by_field_name("operator") if parent.type == "binary_expression" else None
        if (parent.type in ("ternary_expression", "if_statement")
                and parent.child_by_field_name("condition") != node) \
                or (operator is not None and operator.type in ("&&", "||")
                    and parent.child_by_field_name("right") == node) \
                or (parent.type in LOOPS and node in (parent.child_by_field_name("body"),
                                                      parent.child_by_field_name("increment"))):
            return (node.start_byte, node.end_byte)
        node = parent
    return None


def _in_choice(node: Node) -> bool:
    """Whether ``node`` runs only on some paths through the rule."""
    return _branch(node) is not None


def _entry(node: Node, source: bytes, names: _Names) -> str | None:
    """``DNSM.<field>[<key>]`` where ``node`` is an entry of a ``DNSM`` field's
    map (``x.h[k]`` or ``x.h.k``), read directly or through a local holding the
    field; None otherwise."""
    if node.type == "subscript_expression":
        key = node.child_by_field_name("index")
    elif node.type == "member_expression":
        key = node.child_by_field_name("property")
    else:
        return None
    step = node.child_by_field_name("object")
    if key is None or step is None:
        return None
    if node.type == "subscript_expression":
        listed = _table_field(step, source, names.tables)
        if listed is not None:
            return f"DNSM.{listed[0]}[{text_of(key, source)}]"
    if _property(step, source) != "h":
        return None
    holder = step.child_by_field_name("object")
    if holder is None:
        return None
    if holder.type == "identifier":
        field = _held(names.fields.get(text_of(holder, source), []), node)
    else:
        found = _table_field(holder, source, names.tables)
        field = found[0] if found is not None else None
    return f"DNSM.{field}[{text_of(key, source)}]" if field is not None else None


def _name(node: Node, source: bytes, names: _Names) -> str:
    """What a local or field is called: a ``DNSM`` field or entry by its field
    whatever alias reads it."""
    entry = _entry(node, source, names)
    if entry is not None:
        return entry
    field = _table_field(node, source, names.tables)
    return f"DNSM.{field[0]}" if field is not None else text_of(node, source)


def _local(node: Node, source: bytes, names: _Names) -> str | None:
    """The local ``node`` is assigned to, where it is a declaration's or assignment's whole value."""
    parent = node.parent
    if parent is None:
        return None
    if parent.type == "variable_declarator" and parent.child_by_field_name("value") == node:
        name = parent.child_by_field_name("name")
        return _name(name, source, names) if name is not None else None
    if parent.type == "assignment_expression" and parent.child_by_field_name("right") == node:
        left = parent.child_by_field_name("left")
        return _name(left, source, names) if left is not None else None
    if parent.type == "augmented_assignment_expression":
        left = parent.child_by_field_name("left")
        return _name(left, source, names) if left is not None else None
    if parent.type == "arguments":
        return names.pushes.get((node.start_byte, node.end_byte))
    return None


def _read_index(root: Node, source: bytes, names: _Names) -> dict[str, list[Node]]:
    """Every read of every local, ``DNSM`` field or field entry, by its name."""
    found: dict[str, list[Node]] = {}
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type in ("identifier", "member_expression") or _entry(node, source, names) is not None:
            parent = node.parent
            written = parent is not None and (
                (parent.type == "variable_declarator" and parent.child_by_field_name("name") == node)
                or (parent.type == "assignment_expression" and parent.child_by_field_name("left") == node))
            if not written:
                name = _name(node, source, names)
                found.setdefault(name, []).append(node)
                if name.startswith("DNSM.") and "[" in name:
                    # An entry read is also a read of its whole field, and one
                    # by a computed key may read any entry.
                    field, key = name[:-1].split("[", 1)
                    found.setdefault(field, []).append(node)
                    if not _literal_key(key):
                        found.setdefault(f"{field}[*]", []).append(node)
                continue
        stack.extend(node.children)
    return found


def _literal_key(key: str) -> bool:
    """Whether an entry's key is written out: a number or a quoted string."""
    return key.isdigit() or (len(key) > 1 and key[0] == key[-1] and key[0] in "\"'")


def _reads_of(walk: _Walk, local: str) -> list[Node]:
    """Every read of ``local``; for an entry, the reads of its field by a
    computed key too."""
    found = list(walk.reads.get(local, []))
    if local.startswith("DNSM.") and local.endswith("]"):
        found += walk.reads.get(local.split("[", 1)[0] + "[*]", [])
    return found


def _write_index(root: Node, source: bytes,
                 names: _Names) -> dict[str, list[tuple[int, tuple[int, int] | None]]]:
    """Where each local, field or entry is assigned a new value, by its name:
    where the assignment ends, and the part of the rule it runs in only on some
    paths (None where it always runs)."""
    found: dict[str, list[tuple[int, tuple[int, int] | None]]] = {}
    for node in _walk(root):
        if node.type == "variable_declarator":
            target = node.child_by_field_name("name")
        elif node.type == "assignment_expression":
            target = node.child_by_field_name("left")
        else:
            continue
        if target is not None:
            found.setdefault(_name(target, source, names), []).append((node.end_byte, _branch(node)))
    return found


def _replaced(writes: list[tuple[int, tuple[int, int] | None]], after: int, read: Node) -> bool:
    """Whether a write between ``after`` and ``read`` always runs before it: one
    that always runs, or one on a path the read is on too (``s = i++`` ahead of
    ``X[s]`` in the same loop body). ``bun_u && (t.h.X = i)`` does not."""
    return any(after < end <= read.start_byte
               and (span is None or span[0] <= read.start_byte < span[1])
               for end, span in writes)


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


def _is_one(node: Node, source: bytes) -> bool:
    return _number(node) and text_of(node, source).strip("()") == "1"


class _Walk:
    """One rule's code, its reads indexed, and the place of each read worked once."""

    def __init__(self, source: bytes, root: Node) -> None:
        self.source = source
        tables = _aliases(root, source)
        self.names = _Names(tables, _field_locals(root, source, tables),
                            _pushes(root, source, tables))
        self.reads = _read_index(root, source, self.names)
        self.writes = _write_index(root, source, self.names)
        self._places: dict[tuple[int, int], set[Stacking]] = {}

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
            if parent.type == "augmented_assignment_expression":
                members, group = max(members, 2), parent.start_byte
            writes = [] if local.startswith("DNSM.") else walk.writes.get(local, [])
            later = [read for read in _reads_of(walk, local)
                     if read.start_byte > child.end_byte and not _replaced(writes, child.end_byte, read)]
            if not later:
                return {Stacking("stored")}
            return {_through(outer, members, group) for read in later for outer in walk.place(read)}
        if parent.type == "binary_expression":
            op = _op(parent, source)
            left, right = parent.child_by_field_name("left"), parent.child_by_field_name("right")
            other = right if left == child else left
            if op in ("+", "-"):
                top = _sum_top(child, source)
                leaves = _leaves(top, source)
                terms = [one for one in leaves if not _number(one)]
                if any(_is_one(one, source) for one in leaves):
                    inverted = _divides(top, source)
                    kind = "percent" if hundredths else "multiplier"
                    joined = _joined(top, walk)
                    if joined:
                        return {Stacking(f"{kind} group", group=joined, divides=inverted)}
                    if len(terms) > 1 or members > 1:
                        return {Stacking(f"{kind} group", group=f"{top.start_byte if len(terms) > 1 else group}",
                                         divides=inverted)}
                    return {Stacking(kind, divides=inverted)}
                members, group, child = max(members, len(terms)), top.start_byte, top
                continue
            if op == "/" and left == child and right is not None and _number(right):
                hundredths = hundredths or text_of(right, source).strip("()") == "100"
                child = _up(parent, source)
                continue
            if op == "*" and _number(other):
                child = _up(parent, source)
                continue
            if op in ("*", "/"):
                inverted = _divides(child, source)
                if members > 1:
                    return {Stacking("multiplier group", group=f"{group}", divides=inverted)}
                return {Stacking("multiplier", divides=inverted)}
            if op in ("==", "!=", "===", "!==", "<", ">", "<=", ">=", "&&", "||"):
                return {Stacking("gate")}
            return {Stacking("unclassified", code=text_of(parent, source)[:160])}
        if parent.type == "arguments":
            called = _callee(parent.parent, source)
            if called == "min":
                return {Stacking("cap")}
            if called == "max":
                return {Stacking("floor")}
            if called == "pow":
                return {Stacking("power")}
        if parent.type == "ternary_expression":
            return {Stacking("gate")}
        return {Stacking("unclassified", code=text_of(parent, source)[:160])}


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
        if len(places) > 1:
            places.discard(Stacking("stored"))
    return found
