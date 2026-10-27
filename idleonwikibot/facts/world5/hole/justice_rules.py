"""How the Justice monument picks its next case, and the marks a verdict leaves for later picks.

The monument keeps its state in its screen's ``_GenINFO``: a slot per currency,
named by the verdict code's own loop::

    this._DT1 = "m,c,h,d,r" ... I[Math.round(132 + s + 4 * Math.floor(s / 4))] += JusticeAccept(letter)

so ``m`` is slot 132, ``c`` 133, ``h`` 134, ``d`` 135 and ``r`` 140. The case
being heard is the slot ``HolesInfo[62]`` is read at; the cases heard so far the
slot the picker counts with ``0 == (heard + 1) % N``. Marks live on
``_GenINFO[143].h``: ``TimmyRejections``, ``ChestMag`` and the rest.

The picker splits on ``0 == (heard + 1) % N`` (every ``N``-th case is the
harbinger's) and, in each branch, sets the case: a number, a ``randomInt``
range, a list, or a redraw (``for (; <excluded>; ) case = randomInt(0, cases - 1)``
draws again while any excluded part holds). Each pick is read with the tests
guarding it (``core.extract.guards``) as **atoms**:

- ``{"every": N, "at": r}``: the cases heard plus one leave ``r`` over ``N``;
- ``{"stat": letter, "op": op, "value": n}``: a currency compared with a number;
- ``{"mark": name, "op": op, "value": n}``: a mark's count compared;
- ``{"mark": name, "held": bool}``: a mark held, or not;
- ``{"case": op, "value": n}``: the case drawn compared (a redraw's exclusions);
- ``{"npc": n}``: the case's speaker (``HolesInfo[62][case]``'s first field);
- ``{"verdict": n}``: the verdict given (``this._DN1``: 0 approve, 1 reject);
- ``{"chance": expression}``: ``randomFloat() < expression``, its slots named by letter;
- ``{"not": [atoms]}``: a test negated whole;
- ``{"code": text}``: a test of no known kind, kept as written.

The changes: every assignment to a currency or a mark under a case, speaker or verdict test.

Every test is read on its syntax tree, and an expression is written from the tree with
its slots, marks and verdict amounts named.
"""

from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract import nodes
from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.code_reads import text_or_blank
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.guards import Guard, conjoined, disjoined, guards, valued
from idleonwikibot.facts.shapes.anchors import Name, canonical_of, occurrences
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.links import read_on
from idleonwikibot.models._core.base import Model

#: The list of cases, which the picker and the monument's code read.
CASES = Name("HolesInfo")
CASES_AT = "62"
#: Cases drawn from all of them.
ANY = "random.randomInt(0, round(CustomLists.h.HolesInfo[62].length - 1))"
RANGE = ("random.randomInt($from, $to)", {"from": Int(0, 10**6), "to": Int(0, 10**6)})
#: The letters loop's slot formula: its base, its step and the size of a step's group.
FORMULA = ("round($base + $_ + $step * floor($_ / $size))", {"base": Int(0, 10**6), "step": Int(0, 10**6),
                                                              "size": Int(1, 10**6)})
#: How far after the letters the slot formula is written.
FORMULA_WITHIN = 400
COMPARISONS = ("===", "!==", "==", "!=", "<=", ">=", "<", ">")
FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "==": "==", "!=": "!=", "===": "==", "!==": "!="}
#: The case's speaker: the first field of its line.
NPC = '("" + CustomLists.h.HolesInfo[62][$_]).split("|")[0]'
VERDICT = "this._DN1"
HELD = "Object.prototype.hasOwnProperty.call"
#: A verdict's amount for a letter: ``RunCodeOfTypeXforThingY("JusticeAccept", letter)``.
AMOUNT = "_customBlock_RunCodeOfTypeXforThingY"
AMOUNTS = {"JusticeAccept": "approve", "JusticeReject": "reject"}


def read_justice_rules(root: Node, source: bytes) -> Record:
    """The letters' slots, the picker's picks and redraws, and the marks the picker reads.

    Raises:
        FactNotFound: If the letters loop or the picker is not found once.
    """
    letters = _letters(root, source)
    picker, heard, every = _picker(root, source)
    case = _case_slot(picker)
    reader = _Atoms(letters, case, heard, source)
    picks: list[Record] = []
    redraws: list[Record] = []
    for node in _all(picker, "assignment_expression"):
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")
        if left is None or right is None or _slot(left, source) != case:
            continue
        value = unwrapped(right)
        drawn_tree = canonical_of(value)
        loop = _loop(node)
        tests = [one for one in guards(node, source) if _inside(one, picker)]
        if read_on(ANY, drawn_tree, {}) is not None and loop is not None:
            condition = loop.child_by_field_name("condition")
            if condition is not None:
                for part in disjoined(valued(condition), source):
                    redraws.append({"when": [reader.atom(Guard(text_of(one, source), node=one))
                                             for one in conjoined(part, source)]})
            continue
        drawn: Record
        if (found := read_on(RANGE[0], drawn_tree, RANGE[1])) is not None:
            drawn = {"from": found["from"], "to": found["to"]}
        elif value.type == "number":
            drawn = {"cases": [int(literal(value, source))]}
        elif _from_list(value, source) and (listed := _listed(node, source)) is not None:
            drawn = {"cases": listed}
        else:
            raise FactNotFound(f"a Justice pick is none of the known kinds: `{reader.plain(value)[:80]}`")
        picks.append({**drawn, "when": [reader.atom(one) for one in reversed(tests)]})
    if not picks:
        raise FactNotFound("the Justice picker sets no case")
    changes = _changes(root, source, reader)
    return {"letters": letters, "every": every, "picks": picks, "redraws": redraws, "changes": changes}



def _whole(node: Node, source: bytes) -> int | None:
    """A whole number as the code writes it, digits only."""
    said = text_or_blank(node, source)
    return int(said) if node.type == "number" and said.isdigit() else None


def _number(node: Node, source: bytes) -> float | None:
    """A number as the code writes it, ``-`` allowed, no exponent."""
    if node.type == "unary_expression" and nodes.operator(node) == "-":
        inner = node.child_by_field_name("argument")
        found = _number(inner, source) if inner is not None and inner.type == "number" else None
        return None if found is None else -found
    if node.type != "number":
        return None
    said = text_or_blank(node, source)
    whole, dot, part = said.partition(".")
    plain = (whole.isdigit() and (not dot or part.isdigit())) or (whole == "" and bool(dot) and part.isdigit())
    return float(said) if plain else None


def _slot(node: Node | None, source: bytes) -> int | None:
    """``N`` of ``this._GenINFO[N]``."""
    if node is None or node.type != "subscript_expression":
        return None
    read, index = node.child_by_field_name("object"), node.child_by_field_name("index")
    if read is None or index is None or text_or_blank(read, source) != "this._GenINFO":
        return None
    return _whole(index, source)


def _mark(node: Node | None, source: bytes) -> str | None:
    """``W`` of ``this._GenINFO[K].h.W``."""
    if node is None or node.type != "member_expression":
        return None
    held, named = node.child_by_field_name("object"), node.child_by_field_name("property")
    if held is None or named is None or held.type != "member_expression" or text_or_blank(
            held.child_by_field_name("property"), source) != "h" or _slot(held.child_by_field_name("object"), source) is None:
        return None
    return text_or_blank(named, source)


def _as_number(node: Node, source: bytes) -> Node | None:
    """``x`` of ``c.asNumber(x)``, or None."""
    if node.type != "call_expression" or text_or_blank(node.child_by_field_name("function"), source) != "c.asNumber":
        return None
    arguments = node.child_by_field_name("arguments")
    given = arguments.named_children if arguments is not None else []
    return given[0] if len(given) == 1 else None


def _random(node: Node, source: bytes, method: str) -> bool:
    """Whether ``node`` is ``x.method()`` with no arguments, ``x`` a name."""
    if node.type != "call_expression":
        return False
    function, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
    if function is None or function.type != "member_expression" or arguments is None or arguments.named_children:
        return False
    receiver = function.child_by_field_name("object")
    return receiver is not None and receiver.type == "identifier" and text_or_blank(
        function.child_by_field_name("property"), source) == method


def _number_text(value: float) -> str:
    return f"{round(value, 6):g}"


def _unparenthesised(said: str) -> str:
    """Brackets around one name dropped, where they are not a call's: ``(h)`` is ``h``."""
    out, at = [], 0
    while at < len(said):
        if said[at] == "(" and (at == 0 or not (said[at - 1].isalnum() or said[at - 1] in "_.")):
            end = said.find(")", at + 1)
            inner = said[at + 1 : end] if end > at + 1 else ""
            if inner and all(one.isalnum() or one == "_" for one in inner):
                out.append(inner)
                at = end + 1
                continue
        out.append(said[at])
        at += 1
    return "".join(out)


class _Atoms:
    """A test as an atom, its slots named by letter."""

    def __init__(self, letters: dict[str, int], case: int, heard: int, source: bytes) -> None:
        self.names = {slot: letter for letter, slot in letters.items()}
        self.case = case
        self.heard = heard
        self.source = source

    def slots(self) -> dict[int, str]:
        return dict(self.names)

    def atom(self, guard: Guard) -> Record:
        if guard.node is None:
            return {"code": " ".join(guard.text.split())}
        found = self._one(guard.node)
        if guard.negated:
            if "not" in found or "code" in found:
                return {"not": [found]}
            if "held" in found:
                return {**found, "held": not found["held"]}
            return {"not": [found]}
        return found

    def _one(self, node: Node) -> Record:
        source = self.source
        parts = self._and(node)
        if len(parts) > 1:
            return {"all": [self._one(part) for part in parts]}
        operator = nodes.operator(node) if node.type == "binary_expression" else ""
        left = node.child_by_field_name("left") if operator else None
        right = node.child_by_field_name("right") if operator else None
        if operator == "==" and left is not None and right is not None and _whole(left, source) is not None:
            one_in = read_on(RANGE[0], canonical_of(right), RANGE[1]) if _random_int(right, source) else None
            if one_in is not None:
                return {"chance": f"1/{one_in['to'] - one_in['from'] + 1}"}
            every = _every(node, source)
            if every is not None and every[1] == self.heard:
                return {"every": every[2], "at": every[0]}
        held = self._held(node)
        if held is not None:
            return held
        if operator in COMPARISONS and left is not None and right is not None:
            if _random(left, source, "randomFloat") and operator == "<":
                return {"chance": self.expression(right)}
            if _random(right, source, "randomFloat") and operator == ">":
                return {"chance": self.expression(left)}
            if _random(right, source, "randomFloat") and operator == "<=" and (low := _number(left, source)) is not None:
                return {"chance": _number_text(1 - low)}
            if _random(left, source, "randomFloat") and operator == ">=" and (high := _number(right, source)) is not None:
                return {"chance": _number_text(1 - high)}
            offset = self._offset(unwrapped(right))
            if offset is not None and self._slot_read(unwrapped(left)) is not None:
                return {"case": FLIP[FLIP[operator]], "value": offset[0], "plus": offset[1]}
            if _number(left, source) is not None and _number(right, source) is None:
                left, right, operator = right, left, FLIP[operator]
            value = _number(right, source)
            if value is not None:
                return self._compared(unwrapped(left), FLIP[FLIP[operator]], value)
        return {"code": self.plain(node)}

    def _and(self, node: Node) -> list[Node]:
        """``a && b`` at the top, each part unwrapped; the node alone otherwise."""
        if node.type != "binary_expression" or nodes.operator(node) != "&&":
            return [node]
        left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
        if left is None or right is None:
            return [node]
        return [*self._and(left), unwrapped(right)] if nodes.operator(left) == "&&" and left.type == "binary_expression" \
            else [unwrapped(left), unwrapped(right)]

    def _held(self, node: Node) -> Record | None:
        """``[!]hasOwnProperty.call(this._GenINFO[K].h, "W")``: the mark held, or not."""
        negated = node.type == "unary_expression" and nodes.operator(node) == "!"
        call = node.child_by_field_name("argument") if negated else node
        if call is None or call.type != "call_expression" or text_or_blank(call.child_by_field_name("function"), self.source) != HELD:
            return None
        arguments = call.child_by_field_name("arguments")
        given = arguments.named_children if arguments is not None else []
        if len(given) != 2 or given[1].type != "string" or given[0].type != "member_expression":
            return None
        holder = given[0]
        if text_or_blank(holder.child_by_field_name("property"), self.source) != "h" \
                or _slot(holder.child_by_field_name("object"), self.source) is None:
            return None
        return {"mark": str(literal(given[1], self.source)), "held": not negated}

    def _offset(self, node: Node) -> tuple[int, str] | None:
        """``N`` and ``W`` of ``Math.round(N + this._GenINFO[K].h.W)``."""
        if node.type != "call_expression" or text_or_blank(node.child_by_field_name("function"), self.source) != "Math.round":
            return None
        arguments = node.child_by_field_name("arguments")
        given = arguments.named_children if arguments is not None else []
        summed = given[0] if len(given) == 1 else None
        if summed is None or summed.type != "binary_expression" or nodes.operator(summed) != "+":
            return None
        base, marked = summed.child_by_field_name("left"), summed.child_by_field_name("right")
        number = _whole(base, self.source) if base is not None else None
        inner = _as_number(marked, self.source) if marked is not None else None
        name = _mark(inner if inner is not None else marked, self.source)
        return (number, name) if number is not None and name is not None else None

    def _slot_read(self, node: Node) -> int | None:
        """The slot a read is, ``c.asNumber`` around it or not."""
        inner = _as_number(node, self.source)
        return _slot(inner if inner is not None else node, self.source)

    def _compared(self, subject: Node, op: str, value: float) -> Record:
        number: float | int = int(value) if value == int(value) else value
        inner = _as_number(subject, self.source)
        if inner is not None:
            subject = unwrapped(inner)
        op = {"===": "==", "!==": "!="}.get(op, op)
        index = _slot(subject, self.source)
        if index is not None:
            if index == self.case:
                return {"case": op, "value": number}
            if index in self.names:
                return {"stat": self.names[index], "op": op, "value": number}
            if index == self.heard:
                return {"heard": op, "value": number}
        mark = _mark(subject, self.source)
        if mark is not None:
            return {"mark": mark, "op": op, "value": number}
        if op == "==" and read_on(NPC, canonical_of(subject), {}) is not None:
            return {"npc": number}
        if op == "==" and text_or_blank(subject, self.source) == VERDICT:
            return {"verdict": number}
        return {"code": f"{self.plain(subject)} {op} {number}"}

    def plain(self, node: Node) -> str:
        """The code as written, ``c.asNumber`` dropped around a slot or a mark."""
        return _written(node, self.source, self._plain_swap)

    def _plain_swap(self, node: Node) -> str | None:
        inner = _as_number(node, self.source)
        if inner is not None and (_slot(inner, self.source) is not None or _mark(inner, self.source) is not None):
            return text_or_blank(inner, self.source)
        return None

    def expression(self, node: Node) -> str:
        """The expression with each slot named by its letter, each mark by its name, a verdict's amount
        as ``approve_<letter>`` or ``reject_<letter>``, and ``c.asNumber`` dropped."""
        return _unparenthesised(_written(node, self.source, self._named))

    def _named(self, node: Node) -> str | None:
        source = self.source
        inner = _as_number(node, source)
        if inner is not None and (_slot(inner, source) is not None or _mark(inner, source) is not None):
            return self._named(inner)
        mark = _mark(node, source)
        if mark is not None:
            return mark
        amount = self._amount(node)
        if amount is not None:
            return amount
        index = _slot(node, source)
        if index is not None:
            return self.names.get(index, "case" if index == self.case else f"slot{index}")
        return None

    def _amount(self, node: Node) -> str | None:
        """``approve_m`` for ``x._customBlock_RunCodeOfTypeXforThingY("JusticeAccept","m")``."""
        if node.type != "call_expression":
            return None
        function = node.child_by_field_name("function")
        receiver = function.child_by_field_name("object") if function is not None and function.type == "member_expression" else None
        if function is None or receiver is None or receiver.type != "identifier" or text_or_blank(function.child_by_field_name("property"), self.source) != AMOUNT:
            return None
        arguments = node.child_by_field_name("arguments")
        given = arguments.named_children if arguments is not None else []
        if len(given) != 2 or any(one.type != "string" for one in given):
            return None
        kind, letter = (str(literal(one, self.source)) for one in given)
        if kind not in AMOUNTS or len(letter) != 1 or not (letter.isalnum() or letter == "_"):
            return None
        return f"{AMOUNTS[kind]}_{letter}"


def _written(node: Node, source: bytes, swap: Callable[[Node], str | None]) -> str:
    """The code as written, spacing collapsed, with each part ``swap`` names rewritten."""
    out: list[str] = []

    def emit(one: Node) -> None:
        swapped = swap(one)
        if swapped is not None:
            out.append(swapped)
            return
        if not one.children:
            out.append(text_or_blank(one, source))
            return
        at = one.start_byte
        for child in one.children:
            out.append(source[at : child.start_byte].decode("utf-8", "replace"))
            emit(child)
            at = child.end_byte
        out.append(source[at : one.end_byte].decode("utf-8", "replace"))

    emit(node)
    return " ".join("".join(out).split())


def _random_int(node: Node, source: bytes) -> bool:
    """Whether ``node`` is ``x.randomInt(a, b)`` with two whole numbers."""
    if node.type != "call_expression":
        return False
    function, arguments = node.child_by_field_name("function"), node.child_by_field_name("arguments")
    receiver = function.child_by_field_name("object") if function is not None and function.type == "member_expression" else None
    given = arguments.named_children if arguments is not None else []
    return (function is not None and receiver is not None and receiver.type == "identifier"
            and text_or_blank(function.child_by_field_name("property"), source) == "randomInt"
            and len(given) == 2 and all(_whole(one, source) is not None for one in given))


def _every(node: Node, source: bytes) -> tuple[int, int, int] | None:
    """``(r, slot, N)`` of ``r == (slot + 1) % N``, the slot read with ``c.asNumber`` or not."""
    if node.type != "binary_expression" or nodes.operator(node) != "==":
        return None
    left, right = node.child_by_field_name("left"), node.child_by_field_name("right")
    at = _whole(left, source) if left is not None else None
    if at is None or right is None:
        return None
    kept = unwrapped(right)
    if kept.type != "binary_expression" or nodes.operator(kept) != "%":
        return None
    counted, every = kept.child_by_field_name("left"), kept.child_by_field_name("right")
    size = _whole(every, source) if every is not None else None
    summed = unwrapped(counted) if counted is not None else None
    if size is None or summed is None or summed.type != "binary_expression" or nodes.operator(summed) != "+":
        return None
    read, one = summed.child_by_field_name("left"), summed.child_by_field_name("right")
    if read is None or one is None or _whole(one, source) != 1:
        return None
    read = unwrapped(read)
    inner = _as_number(read, source)
    slot = _slot(inner if inner is not None else read, source)
    return (at, slot, size) if slot is not None else None


def _letters(root: Node, source: bytes) -> dict[str, int]:
    """The letters loop: ``this._DT1 = "m,c,..."``, then the slot formula after it."""
    for one in occurrences(root, source, Name("_DT1")):
        member = one.parent
        assigned = member.parent if member is not None else None
        if assigned is None or assigned.type != "assignment_expression" or assigned.child_by_field_name("left") != member:
            continue
        value = assigned.child_by_field_name("right")
        said = str(literal(value, source)) if value is not None and value.type == "string" else ""
        letters = said.split(",")
        if not said or not all(len(letter) == 1 and "a" <= letter <= "z" for letter in letters):
            continue
        holder: Node = assigned
        while holder.parent is not None and holder.end_byte < assigned.end_byte + FORMULA_WITHIN:
            holder = holder.parent
        for slot in occurrences(holder, source, Name("_GenINFO")):
            subscript = slot.parent.parent if slot.parent is not None else None
            if subscript is None or subscript.start_byte < assigned.end_byte:
                continue
            if subscript.end_byte > assigned.end_byte + FORMULA_WITHIN:
                break
            index = subscript.child_by_field_name("index") if subscript.type == "subscript_expression" else None
            formula = read_on(FORMULA[0], canonical_of(index), FORMULA[1]) if index is not None else None
            if formula is not None:
                base, step, size = formula["base"], formula["step"], formula["size"]
                return {letter: base + at + step * (at // size) for at, letter in enumerate(letters)}
    raise FactNotFound("the Justice letters loop is not found")


def _reads_cases(one: Node, source: bytes) -> bool:
    """Whether a ``HolesInfo`` name is read at the cases' index."""
    read = one.parent
    subscript = read.parent if read is not None else None
    return subscript is not None and subscript.type == "subscript_expression" \
        and subscript.child_by_field_name("object") == read \
        and text_or_blank(subscript.child_by_field_name("index"), source) == CASES_AT


def _picker(root: Node, source: bytes) -> tuple[Node, int, int]:
    """The ``if (0 == (heard + 1) % N)`` the picker splits on: the node, the heard slot, ``N``."""
    found: dict[tuple[int, int], tuple[Node, int, int]] = {}
    for one in occurrences(root, source, CASES):
        subscript = one.parent.parent if one.parent is not None else None
        counted = subscript.parent if subscript is not None else None
        if not _reads_cases(one, source) or counted is None or counted.type != "member_expression" \
                or text_or_blank(counted.child_by_field_name("property"), source) != "length":
            continue
        node: Node | None = one
        while node is not None:
            if node.type == "if_statement":
                condition = node.child_by_field_name("condition")
                every = _every(valued(condition), source) if condition is not None else None
                if every is not None and every[0] == 0:
                    found[(node.start_byte, node.end_byte)] = (node, every[1], every[2])
            node = node.parent
    if len(found) != 1:
        raise FactNotFound(f"the Justice picker is in {len(found)} places, not one")
    return next(iter(found.values()))


def _case_slot(picker: Node) -> int:
    """The slot the redraw draws into: the case being heard."""
    tree = canonical_of(picker)
    for one in sorted(tree.walk(), key=lambda node: node.start):
        found = read_on(f"this._GenINFO[$slot] = {ANY}", one, {"slot": Int(0, 10**6)})
        if found is not None:
            return int(found["slot"])
    raise FactNotFound("the Justice picker draws no case from all of them")


def _loop(node: Node) -> Node | None:
    """The ``for`` whose body is this assignment, if it is one."""
    parent = node.parent
    while parent is not None and parent.type in ("expression_statement", "parenthesized_expression"):
        parent = parent.parent
    return parent if parent is not None and parent.type == "for_statement" else None


def _from_list(node: Node, source: bytes) -> bool:
    """Whether ``node`` is ``this._DT2.split(",")[...]``."""
    if node.type != "subscript_expression":
        return False
    split = node.child_by_field_name("object")
    if split is None or split.type != "call_expression" or text_or_blank(split.child_by_field_name("function"), source) != "this._DT2.split":
        return False
    arguments = split.child_by_field_name("arguments")
    given = arguments.named_children if arguments is not None else []
    return len(given) == 1 and given[0].type == "string" and literal(given[0], source) == ","


def _listed(node: Node, source: bytes) -> list[int] | None:
    """The list ``this._DT2 = "21,22,..."`` set just before a pick from it."""
    sequence = node.parent
    while sequence is not None and sequence.type not in ("sequence_expression", "statement_block", "program"):
        sequence = sequence.parent
    if sequence is None:
        return None
    found = None
    for one in _all(sequence, "assignment_expression"):
        if one.end_byte > node.start_byte:
            continue
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        if text_or_blank(left, source) != "this._DT2" or right is None or right.type != "string":
            continue
        said = str(literal(right, source))
        if said and all(char.isdigit() or char == "," for char in said):
            found = said
    return [int(one) for one in found.split(",")] if found is not None else None


def _inside(guard: Guard, outer: Node) -> bool:
    node = guard.node
    return node is not None and outer.start_byte <= node.start_byte and node.end_byte <= outer.end_byte


def _changes(root: Node, source: bytes, reader: _Atoms) -> list[Record]:
    """Every change the monument's code makes to a currency or a mark under one of its own tests.

    Only code in a function that reads the cases (``HolesInfo[62]``) is the
    monument's; the screen's other tests (its map, its menu) are left out of
    ``when``, and a change none of the monument's tests guard is left out. A
    temporary stored into a mark (``n = mark + 1, i.h.mark = n``) is read as
    the value it holds.
    """
    out: list[Record] = []
    slots = reader.slots()
    for function in _functions(root, source):
        for node in _all(function, "assignment_expression"):
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if left is None or right is None:
                continue
            slot = _slot(left, source)
            mark = _changed_mark(left, source)
            if slot not in slots and mark is None:
                continue
            tests = guards(node, source)
            atoms = [atom for atom in (reader.atom(one) for one in reversed(tests)) if _about_justice(atom)]
            if not atoms:
                continue
            value = unwrapped(right)
            if value.type == "identifier":
                value = _temporary(node, text_or_blank(value, source), source) or value
            what = {"stat": slots[slot]} if slot in slots else {"mark": mark or ""}
            out.append({**what, "value": reader.expression(value), "when": atoms})
    return out


def _changed_mark(node: Node, source: bytes) -> str | None:
    """``W`` of ``this._GenINFO[K].h.W`` or ``name.h.W``."""
    if node.type != "member_expression":
        return None
    held, named = node.child_by_field_name("object"), node.child_by_field_name("property")
    if held is None or named is None or held.type != "member_expression" \
            or text_or_blank(held.child_by_field_name("property"), source) != "h":
        return None
    holder = held.child_by_field_name("object")
    if holder is None or not (holder.type == "identifier" or _slot(holder, source) is not None):
        return None
    return text_or_blank(named, source)


def _functions(root: Node, source: bytes) -> list[Node]:
    """The innermost functions that read the cases."""
    found: dict[tuple[int, int], Node] = {}
    for one in occurrences(root, source, CASES):
        if not _reads_cases(one, source):
            continue
        node: Node | None = one
        while node is not None:
            if node.type == "function_expression":
                found[(node.start_byte, node.end_byte)] = node
            node = node.parent
    listed = sorted(found.values(), key=lambda one: one.start_byte)
    return [one for one in listed
            if not any(other is not one and one.start_byte <= other.start_byte and other.end_byte <= one.end_byte
                       for other in listed)]


def _about_justice(atom: Record) -> bool:
    """Whether an atom tests the monument's state: a case, a speaker, a verdict, a currency, a mark or a chance."""
    if "not" in atom:
        return all(_about_justice(one) for one in atom["not"])
    if "all" in atom:
        return all(_about_justice(one) for one in atom["all"])
    return "code" not in atom


def _temporary(node: Node, name: str, source: bytes) -> Node | None:
    """The value a temporary was given just before it is stored: ``n = mark + 1, i.h.mark = n``."""
    sequence = node.parent
    while sequence is not None and sequence.type != "sequence_expression":
        sequence = sequence.parent
    if sequence is None:
        return None
    found: Node | None = None
    for one in _all(sequence, "assignment_expression"):
        if one.start_byte >= node.start_byte:
            break
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        if left is not None and right is not None and text_or_blank(left, source) == name:
            found = right
    return found


def _all(root: Node, kind: str) -> Iterator[Node]:
    stack = [root]
    while stack:
        node = stack.pop()
        if node.type == kind:
            yield node
        stack.extend(reversed(node.children))


class JusticeRulesRecord(Model):
    """The ``justice_rules`` record."""

    #: Each currency letter and its slot.
    letters: dict[str, int]
    #: The harbinger's turn: every this many cases.
    every: int
    #: Each pick: the case, range or list, and its tests.
    picks: list[dict[str, Any]]
    #: Each part of the redraw: a case drawn while it holds is drawn again.
    redraws: list[dict[str, Any]]
    #: Each change to a currency (``stat``) or a mark under a case, speaker or verdict test.
    changes: list[dict[str, Any]]


#: How the Justice monument picks its next case.
JUSTICE_RULES = Fact(
    name="justice_rules",
    at=WHOLE_FILE,
    about="how the Justice monument picks its next case, and the marks a verdict leaves for later picks",
    read=read_justice_rules,
    gives=JusticeRulesRecord,
)
