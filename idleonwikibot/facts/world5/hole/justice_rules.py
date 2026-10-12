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
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.guards import Guard, conjoined, disjoined, guards, valued
from idleonwikibot.models.base import Model

SLOT = r"(?:c\.asNumber\()?this\._GenINFO\[(\d+)\]\)?"
MARKS = r"this\._GenINFO\[(\d+)\]\.h"
#: A slot in an expression, with its ``c.asNumber`` or without.
NAMED_SLOT = r"c\.asNumber\(this\._GenINFO\[(\d+)\]\)|this\._GenINFO\[(\d+)\]"
#: A roll of one in a range: ``1 == randomInt(1, 3)``.
ONE_IN = re.compile(r"^\d+\s*==\s*\w+\.randomInt\((\d+),\s*(\d+)\)$")
#: The letters loop: the letters, and the slot formula's base and step.
LETTERS = re.compile(r'this\._DT1\s*=\s*"([a-z](?:,[a-z])*)"')
FORMULA = re.compile(r"this\._GenINFO\[Math\.round\((\d+)\s*\+\s*\w+\s*\+\s*(\d+)\s*\*\s*Math\.floor\(\w+\s*/\s*(\d+)\)\)\]")
#: The split: every N-th case heard.
EVERY = re.compile(rf"^(\d+)\s*==\s*\(\s*\(?{SLOT}\s*\+\s*1\s*\)\s*%\s*(\d+)$")
#: Cases drawn from all of them.
ANY = re.compile(r"^\w+\.randomInt\(0,\s*Math\.round\(a\.engine\.getGameAttribute\(\"CustomLists\"\)\.h\.HolesInfo\[62\]\.length\s*-\s*1\)\)$")
RANGE = re.compile(r"^\w+\.randomInt\((\d+),\s*(\d+)\)$")
LISTED = re.compile(r'^this\._DT2\.split\(","\)\[')
LIST_SET = re.compile(r'this\._DT2\s*=\s*"([\d,]+)"')
COMPARE = re.compile(r"^(.+?)\s*(===|!==|==|!=|<=|>=|<|>)\s*(.+)$")
NUMBER = re.compile(r"^-?\d+(?:\.\d+)?$|^-?\.\d+$")
MARK = re.compile(rf"^(?:c\.asNumber\()?\(?{MARKS}\.(\w+)\)?\)?$")
HELD = re.compile(rf'^(!)?Object\.prototype\.hasOwnProperty\.call\({MARKS},\s*"(\w+)"\)$')
NPC = re.compile(r'^\(""\+h\.string\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.HolesInfo\[62\]'
                 rf'\[0\|{SLOT}\]\)\)\.split\("\|"\)\[0\]$')
VERDICT = re.compile(r"^this\._DN1$")
RANDOM = re.compile(r"^\w+\.randomFloat\(\)$")
FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<=", "==": "==", "!=": "!=", "===": "==", "!==": "!="}


def read_justice_rules(root: Node, source: bytes) -> Record:
    """The letters' slots, the picker's picks and redraws, and the marks the picker reads.

    Raises:
        FactNotFound: If the letters loop or the picker is not found once.
    """
    letters = _letters(source)
    picker, heard, every = _picker(root, source)
    case = _case_slot(picker, source)
    reader = _Atoms(letters, case, heard)
    picks: list[Record] = []
    redraws: list[Record] = []
    for node in _all(picker, "assignment_expression"):
        left = node.child_by_field_name("left")
        right = node.child_by_field_name("right")
        if left is None or right is None or not re.fullmatch(rf"this\._GenINFO\[{case}\]", text_of(left, source)):
            continue
        value = unwrapped(right)
        said = text_of(value, source)
        loop = _loop(node)
        tests = [one for one in guards(node, source) if _inside(one, picker)]
        if ANY.match(said) and loop is not None:
            condition = loop.child_by_field_name("condition")
            if condition is not None:
                for part in disjoined(valued(condition), source):
                    redraws.append({"when": [reader.atom(Guard(text_of(one, source), node=one))
                                             for one in conjoined(part, source)]})
            continue
        drawn: Record
        if (found := RANGE.match(said)) is not None:
            drawn = {"from": int(found.group(1)), "to": int(found.group(2))}
        elif value.type == "number":
            drawn = {"cases": [int(literal(value, source))]}
        elif LISTED.match(said) and (listed := _listed(node, source)) is not None:
            drawn = {"cases": listed}
        else:
            raise FactNotFound(f"a Justice pick is none of the known kinds: `{said[:80]}`")
        picks.append({**drawn, "when": [reader.atom(one) for one in reversed(tests)]})
    if not picks:
        raise FactNotFound("the Justice picker sets no case")
    changes = _changes(root, source, reader, picker)
    return {"letters": letters, "every": every, "picks": picks, "redraws": redraws, "changes": changes}


class _Atoms:
    """A test as an atom, its slots named by letter."""

    def __init__(self, letters: dict[str, int], case: int, heard: int) -> None:
        self.names = {slot: letter for letter, slot in letters.items()}
        self.case = case
        self.heard = heard

    def slots(self) -> dict[str, int]:
        return {letter: slot for slot, letter in self.names.items()}

    def atom(self, guard: Guard) -> Record:
        said = _plain(guard.text)
        found = self._one(said)
        if guard.negated:
            if "not" in found or "code" in found:
                return {"not": [found]}
            if "held" in found:
                return {**found, "held": not found["held"]}
            return {"not": [found]}
        return found

    def _one(self, said: str) -> Record:
        parts = _split_and(said)
        if len(parts) > 1:
            return {"all": [self._one(part) for part in parts]}
        if (one_in := ONE_IN.match(said)) is not None:
            return {"chance": f"1/{int(one_in.group(2)) - int(one_in.group(1)) + 1}"}
        if (every := EVERY.match(said)) is not None and int(every.group(2)) == self.heard:
            return {"every": int(every.group(3)), "at": int(every.group(1))}
        if (held := HELD.match(said)) is not None:
            return {"mark": held.group(3), "held": held.group(1) is None}
        if (compared := COMPARE.match(said)) is not None:
            left, op, right = compared.group(1).strip(), compared.group(2), compared.group(3).strip()
            if RANDOM.match(left) and op == "<":
                return {"chance": self.expression(right)}
            if RANDOM.match(right) and op == ">":
                return {"chance": self.expression(left)}
            if RANDOM.match(right) and op == "<=" and NUMBER.match(left):
                return {"chance": _number_text(1 - float(left))}
            if RANDOM.match(left) and op == ">=" and NUMBER.match(right):
                return {"chance": _number_text(1 - float(right))}
            offset = re.fullmatch(rf"Math\.round\((\d+)\s*\+\s*{MARKS}\.(\w+)\)", _unwrap(right))
            if offset is not None and re.fullmatch(SLOT, _unwrap(left)):
                return {"case": FLIP[FLIP[op]], "value": int(offset.group(1)), "plus": offset.group(3)}
            if NUMBER.match(left) and not NUMBER.match(right):
                left, right, op = right, left, FLIP[op]
            if NUMBER.match(right):
                return self._compared(_unwrap(left), FLIP[FLIP[op]], float(right))
        return {"code": said}

    def _compared(self, subject: str, op: str, value: float) -> Record:
        number: float | int = int(value) if value == int(value) else value
        wrapped = re.fullmatch(r"c\.asNumber\((.*)\)", subject)
        if wrapped is not None and _balanced(wrapped.group(1)):
            subject = _unwrap(wrapped.group(1))
        op = {"===": "==", "!==": "!="}.get(op, op)
        if (slot := re.fullmatch(SLOT, subject)) is not None:
            index = int(slot.group(1))
            if index == self.case:
                return {"case": op, "value": number}
            if index in self.names:
                return {"stat": self.names[index], "op": op, "value": number}
            if index == self.heard:
                return {"heard": op, "value": number}
        if (mark := MARK.match(subject)) is not None:
            return {"mark": mark.group(2), "op": op, "value": number}
        if NPC.match(subject) and op == "==":
            return {"npc": number}
        if VERDICT.match(subject) and op == "==":
            return {"verdict": number}
        return {"code": f"{subject} {op} {number}"}

    def expression(self, said: str) -> str:
        """The expression with each slot named by its letter, each mark by its name, a verdict's amount
        as ``approve_<letter>`` or ``reject_<letter>``, and ``c.asNumber`` dropped."""
        said = re.sub(rf"{MARKS}\.(\w+)", r"\2", _plain(said))
        said = re.sub(r'\w+\._customBlock_RunCodeOfTypeXforThingY\("Justice(Accept|Reject)","(\w)"\)',
                      lambda m: f"{m.group(1).lower().replace('accept', 'approve')}_{m.group(2)}", said)

        def name(match: re.Match[str]) -> str:
            index = int(match.group(1) or match.group(2))
            return self.names.get(index, "case" if index == self.case else f"slot{index}")

        out = re.sub(NAMED_SLOT, name, _plain(said))
        # Parentheses around one name are the minifier's, not a call's.
        return re.sub(r"(?<![\w.])\((\w+)\)", r"\1", out)


def _letters(source: bytes) -> dict[str, int]:
    text = source.decode("utf-8", "replace")
    for found in LETTERS.finditer(text):
        formula = FORMULA.search(text, found.end(), found.end() + 400)
        if formula is None:
            continue
        base, step, size = (int(one) for one in formula.groups())
        return {letter: base + at + step * (at // size) for at, letter in enumerate(found.group(1).split(","))}
    raise FactNotFound("the Justice letters loop is not found")


def _picker(root: Node, source: bytes) -> tuple[Node, int, int]:
    """The ``if (0 == (heard + 1) % N)`` the picker splits on: the node, the heard slot, ``N``."""
    found: list[tuple[Node, int, int]] = []
    for node in _all(root, "if_statement"):
        condition = node.child_by_field_name("condition")
        said = _plain(text_of(valued(condition), source)) if condition is not None else ""
        every = EVERY.match(said)
        if every is None or int(every.group(1)) != 0:
            continue
        if "HolesInfo[62].length" in text_of(node, source):
            found.append((node, int(every.group(2)), int(every.group(3))))
    if len(found) != 1:
        raise FactNotFound(f"the Justice picker is in {len(found)} places, not one")
    return found[0]


def _case_slot(picker: Node, source: bytes) -> int:
    """The slot the redraw draws into: the case being heard."""
    said = text_of(picker, source)
    found = re.search(r"this\._GenINFO\[(\d+)\]\s*=\s*\w+\.randomInt\(0,\s*Math\.round\(a\.engine\.getGameAttribute"
                      r"\(\"CustomLists\"\)\.h\.HolesInfo\[62\]\.length", said)
    if found is None:
        raise FactNotFound("the Justice picker draws no case from all of them")
    return int(found.group(1))


def _loop(node: Node) -> Node | None:
    """The ``for`` whose body is this assignment, if it is one."""
    parent = node.parent
    while parent is not None and parent.type in ("expression_statement", "parenthesized_expression"):
        parent = parent.parent
    return parent if parent is not None and parent.type == "for_statement" else None


def _listed(node: Node, source: bytes) -> list[int] | None:
    """The list ``this._DT2 = "21,22,..."`` set just before a pick from it."""
    sequence = node.parent
    while sequence is not None and sequence.type not in ("sequence_expression", "statement_block", "program"):
        sequence = sequence.parent
    if sequence is None:
        return None
    before = text_of(sequence, source)[: node.start_byte - sequence.start_byte]
    found = LIST_SET.findall(before)
    return [int(one) for one in found[-1].split(",")] if found else None


def _inside(guard: Guard, outer: Node) -> bool:
    node = guard.node
    return node is not None and outer.start_byte <= node.start_byte and node.end_byte <= outer.end_byte


def _changes(root: Node, source: bytes, reader: _Atoms, picker: Node) -> list[Record]:
    """Every change the monument's code makes to a currency or a mark under a case, speaker or verdict test.

    Only code in a function that reads the cases (``HolesInfo[62]``) is the
    monument's; the screen's other tests (its map, its menu) are left out of
    ``when``. A temporary stored into a mark (``n = mark + 1, i.h.mark = n``) is
    read as the value it holds. A change made where the picker runs, before or
    after it picks, happens each case: its tests may be marks alone.
    """
    turn = _function_of(picker)
    out: list[Record] = []
    slots = {f"this._GenINFO[{slot}]": letter for letter, slot in reader.slots().items()}
    for function in _functions(root, source):
        for node in _all(function, "assignment_expression"):
            left = node.child_by_field_name("left")
            right = node.child_by_field_name("right")
            if left is None or right is None:
                continue
            target = text_of(left, source)
            mark = re.fullmatch(r"(?:this\._GenINFO\[\d+\]|\w+)\.h\.(\w+)", target)
            if target not in slots and mark is None:
                continue
            tests = guards(node, source)
            atoms = [atom for atom in (reader.atom(one) for one in reversed(tests)) if _about_justice(atom)]
            each = turn is not None and (function.start_byte, function.end_byte) == (turn.start_byte, turn.end_byte) and not (picker.start_byte <= node.start_byte < picker.end_byte
                                                              and _picks_case(node, source, reader))
            if not any(key in atom for atom in atoms for key in ("npc", "verdict", "case")) and not (each and atoms):
                continue
            value = _plain(text_of(unwrapped(right), source))
            if unwrapped(right).type == "identifier":
                value = _plain(_temporary(node, value, source) or value)
            what = {"stat": slots[target]} if target in slots else {"mark": mark.group(1) if mark else ""}
            out.append({**what, "value": reader.expression(value), "when": atoms})
    return out


def _function_of(node: Node) -> Node | None:
    parent = node.parent
    while parent is not None and parent.type != "function_expression":
        parent = parent.parent
    return parent


def _picks_case(node: Node, source: bytes, reader: _Atoms) -> bool:
    left = node.child_by_field_name("left")
    return left is not None and text_of(left, source) == f"this._GenINFO[{reader.case}]"


def _functions(root: Node, source: bytes) -> list[Node]:
    """The innermost functions whose text reads the cases."""
    found = [one for one in _all(root, "function_expression") if "HolesInfo[62]" in text_of(one, source)]
    return [one for one in found
            if not any(other is not one and one.start_byte <= other.start_byte and other.end_byte <= one.end_byte
                       for other in found)]


def _about_justice(atom: Record) -> bool:
    """Whether an atom tests the monument's state: a case, a speaker, a verdict, a currency, a mark or a chance."""
    if "not" in atom:
        return all(_about_justice(one) for one in atom["not"])
    if "all" in atom:
        return all(_about_justice(one) for one in atom["all"])
    return "code" not in atom


def _temporary(node: Node, name: str, source: bytes) -> str | None:
    """The value a temporary was given just before it is stored: ``n = mark + 1, i.h.mark = n``."""
    sequence = node.parent
    while sequence is not None and sequence.type != "sequence_expression":
        sequence = sequence.parent
    if sequence is None:
        return None
    found: str | None = None
    for one in _all(sequence, "assignment_expression"):
        if one.start_byte >= node.start_byte:
            break
        left, right = one.child_by_field_name("left"), one.child_by_field_name("right")
        if left is not None and right is not None and text_of(left, source) == name:
            found = text_of(right, source)
    return found


def _number_text(value: float) -> str:
    return f"{round(value, 6):g}"


def _plain(said: str) -> str:
    """Whitespace collapsed and ``c.asNumber(x)`` unwrapped where it wraps one slot or mark."""
    said = re.sub(r"\s+", " ", said).strip()
    return re.sub(r"c\.asNumber\(((?:this\._GenINFO\[\d+\])(?:\.h\.\w+)?)\)", r"\1", said)


def _unwrap(said: str) -> str:
    while said.startswith("(") and said.endswith(")") and _balanced(said[1:-1]):
        said = said[1:-1].strip()
    return said


def _balanced(said: str) -> bool:
    depth = 0
    for char in said:
        depth += char == "("
        depth -= char == ")"
        if depth < 0:
            return False
    return depth == 0


def _split_and(said: str) -> list[str]:
    """``a && b`` at the top level, each part unwrapped."""
    parts, depth, start = [], 0, 0
    for at, char in enumerate(said):
        depth += char == "("
        depth -= char == ")"
        if depth == 0 and said.startswith("&&", at):
            parts.append(said[start:at].strip())
            start = at + 2
    parts.append(said[start:].strip())
    return [_unwrap(one) for one in parts] if len(parts) > 1 else [said]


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
