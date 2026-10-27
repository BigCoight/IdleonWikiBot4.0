"""Two versions of a rule compared into the edits between them, each noted once."""

from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import TYPE_CHECKING

from idleonwikibot.core.diff import reading
from idleonwikibot.core.diff.canonical import mask
from idleonwikibot.core.diff.reading import (
    Call,
    Negated,
    Node,
)
from idleonwikibot.core.diff.structure.term_edits import _TermEdits
from idleonwikibot.core.diff.structure.terms import Context, _Rewrite

if TYPE_CHECKING:
    from idleonwikibot.core.diff.logic import TermEdit
from idleonwikibot.core.diff.structure.parse import (
    Case,
    Choice,
    Statement,
    _canonical,
    expression,
    statements,
)
from idleonwikibot.core.diff.structure.terms import (
    _addends,
    _calls,
    _cancelled,
    _cases,
    _declared_lower,
    _factors,
    _flat,
    _in,
    _joined,
    _keeps_sign,
    _key,
    _same_body,
    _sided,
    _text,
    _wrapper,
)

#: Rule names whose result the player wants smaller: a cost, a requirement, a
#: time. Matched as whole words of the camel-cased name.
_LOWER_IS_BETTER = re.compile(r"Cost|REQ|Req|Time|ToNext")


# ----------------------------------------------------------------------
# reading a change


def edits(before: str, after: str, context: Context | None = None) -> list[TermEdit] | None:
    """What changed between two builds of a rule, or None to show it whole."""
    from idleonwikibot.core.diff.logic import _dedupe

    reader = _Reader(context or Context())
    try:
        found = reader.statements(statements(before), statements(after), "")
    except _Rewrite:
        return None
    return _noted_once(_dedupe(found))


def _noted_once(found: list[TermEdit]) -> list[TermEdit]:
    """Each new rule's body read beside the first edit calling it, not every one."""
    from dataclasses import replace

    seen: set[str] = set()
    out = []
    for edit in found:
        told = edit.told
        for note in _NOTE.findall(told):
            if note in seen:
                told = told.replace(note, "", 1)
            seen.add(note)
        out.append(replace(edit, told=told) if told != edit.told else edit)
    return out


#: The note a reading carries about a rule new in the same patch.
_NOTE = re.compile(r"; `[^`]+` is new in this patch: `[^`]*`")


class _Reader(_TermEdits):
    def __init__(self, context: Context) -> None:
        self.context = context
        self.lower_is_better = bool(_LOWER_IS_BETTER.search(context.rule.partition(".")[2])) or (
            context.rule in _declared_lower()
        )

    # -- statements ----------------------------------------------------

    def statements(
        self, was: tuple[Statement, ...], now: tuple[Statement, ...], where: str
    ) -> list[TermEdit]:
        found: list[TermEdit] = []
        matcher = SequenceMatcher(
            None, [one.key for one in was], [one.key for one in now], autojunk=False
        )
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                for old, new in zip(was[i1:i2], now[j1:j2], strict=True):
                    found += self.statement(old, new, where)
            elif tag == "insert":
                found += [self.step("added", one, where) for one in now[j1:j2]]
            elif tag == "delete":
                found += [self.step("removed", one, where) for one in was[i1:i2]]
            else:
                found += self.wrapped_in_chain(was[i1:i2], now[j1:j2], where)
        return found

    def wrapped_in_chain(
        self, was: tuple[Statement, ...], now: tuple[Statement, ...], where: str
    ) -> list[TermEdit]:
        """Statements that are now one arm of a new if/elif chain, or no longer.

        The arm holding them unchanged is the old behaviour; every other arm is
        a branch the patch added (or, the other way round, removed).
        """
        for inner, outer, kind in ((was, now, "added"), (now, was, "removed")):
            if len(outer) != 1 or outer[0].kind != "chain":
                continue
            same = [case for case in outer[0].cases if _same_body(case.body, inner)]
            if len(same) != 1:
                continue
            return [
                self.branch(kind, case.condition, case.body, where)
                for case in outer[0].cases
                if case is not same[0]
            ]
        raise _Rewrite

    def step(self, kind: str, one: Statement, where: str) -> TermEdit:

        if one.kind == "chain":
            return self.branch(kind, one.cases[0].condition, one.cases[0].body, where)
        text = "; ".join(line.text for line in _flat((one,)))
        told = f"a step, `{reading.tidy(text)}`" + _in(where)
        return _sided(kind, text, told)

    def statement(self, old: Statement, new: Statement, where: str) -> list[TermEdit]:
        if _canonical(old.text) == _canonical(new.text) and old.kind not in ("chain", "block"):
            return []
        if old.kind == "chain":
            return self.chain(old.cases, new.cases, where)
        if old.kind == "block":
            return self.statements(old.cases[0].body, new.cases[0].body, where)
        if old.kind == "line":
            return []
        a, b = expression(old.expr), expression(new.expr)
        if a is None or b is None:
            raise _Rewrite
        named = old.kind == "assign" and mask(old.target) == old.target and len(old.target) > 2
        place = _joined(where, f"`{old.target}`") if named else where
        return self.node(a, b, place, root=True, sign=1)

    def chain(self, was: tuple[Case, ...], now: tuple[Case, ...], where: str) -> list[TermEdit]:
        """An if/elif chain, case by case."""
        old, new = _cases(was), _cases(now)
        common = [atom for atom in old if atom in new]
        if [atom for atom in new if atom in old] != common:
            raise _Rewrite
        found: list[TermEdit] = []
        for atom in common:
            (_, before), (shown, after) = old[atom], new[atom]
            if _same_body(before, after):
                continue
            here = _joined(where, f"the branch for `{shown}`" if shown else "the fallback")
            found += self.statements(before, after, here)
        found += [self.branch("added", *new[atom], where) for atom in new if atom not in old]
        found += [self.branch("removed", *old[atom], where) for atom in old if atom not in new]
        return found

    def branch(self, kind: str, atom: str, body: tuple[Statement, ...], where: str) -> TermEdit:

        name = f"a branch for `{atom}`" if atom else "a fallback"
        text = "; ".join(one.text for one in body)
        told = f"{name}: `{reading.tidy(text)}`" + _in(where)
        return _sided(kind, text, told)

    # -- expressions ---------------------------------------------------

    def node(self, a: Node, b: Node, where: str, root: bool, sign: int) -> list[TermEdit]:
        if _key(a) == _key(b):
            return []
        gated = self.gate(a, b, where)
        if gated is not None:
            return gated
        if isinstance(a, Choice) and isinstance(b, Choice):
            if _canonical(a.condition) == _canonical(b.condition):
                return self.node(a.then, b.then, where, False, sign) + self.node(
                    a.otherwise, b.otherwise, where, False, sign
                )
            if _key(a.then) == _key(b.then) and _key(a.otherwise) == _key(b.otherwise):
                return [self.told("retuned", a.condition, b.condition,
                                  f"the condition `{a.condition}` becomes `{b.condition}`" + _in(where))]
            raise _Rewrite
        for operator in ("+", "*"):
            joined = self.joined(a, b, operator, where, sign)
            if joined is not None:
                return joined
        wrapped = self.wrap(a, b, where, sign, root)
        if wrapped is not None:
            return wrapped
        if (
            isinstance(a, Call) and isinstance(b, Call) and a.name != b.name
            and len(a.args) == len(b.args) == 1
            and {a.name, b.name} <= {"floor", "ceil", "round"}
        ):
            said = f"`{a.name}` becomes `{b.name}` around `{_text(b.args[0])}`" + _in(where)
            return [*self.node(a.args[0], b.args[0], where, False, sign),
                    self.told("retuned", a.name, b.name, said)]
        if isinstance(a, Call) and isinstance(b, Call) and a.name == b.name and len(a.args) == len(b.args):
            found: list[TermEdit] = []
            for at, (left, right) in enumerate(zip(a.args, b.args, strict=True)):
                found += self.node(left, right, where, False, sign if _keeps_sign(a.name, at) else 0)
            return found
        if isinstance(a, Negated) and isinstance(b, Negated):
            return self.node(a.inner, b.inner, where, False, -sign)
        return [self.replaced(a, b, where, root)]


    def wrap(self, a: Node, b: Node, where: str, sign: int, root: bool) -> list[TermEdit] | None:
        """An expression newly passed through `round`, `floor`, a floor or a cap."""
        for outer, inner, kind in ((b, a, "added"), (a, b, "removed")):
            wrapped = _wrapper(outer, inner)
            if wrapped is None:
                continue
            what, held = wrapped
            # A floor or a cap names a wrap only around the old expression
            # itself; around a changed one, the term was reshaped (`1 + K / 100`
            # became `max(1, K)`) and is read as that.
            exact = _key(held) == _key(inner)
            if not exact and (isinstance(outer, Call) and len(outer.args) > 1 or not _calls(held) & _calls(inner)):
                continue
            found = (
                self.node(a, held, where, False, sign)
                if kind == "added"
                else self.node(held, b, where, False, sign)
            )
            around = "the result" if root else f"`{_text(held)}`"
            said = (what if kind == "added" else "the " + what.removeprefix("a ")) + f" on {around}" + _in(where)
            side = ("", _text(outer)) if kind == "added" else (_text(outer), "")
            return [*found, self.told(kind, side[0], side[1], said)]
        return None

    def joined(self, a: Node, b: Node, operator: str, where: str, sign: int) -> list[TermEdit] | None:
        """A sum or a product, compared term by term whatever its brackets."""
        flat = _addends if operator == "+" else _factors
        was, now = flat(a), flat(b)
        if len(was) == 1 and len(now) == 1:
            return None
        if len(was) == 1 and _key(a) not in {_key(node) for _, node in now}:
            return None
        if len(now) == 1 and _key(b) not in {_key(node) for _, node in was}:
            return None
        found: list[TermEdit] = []
        left, right = list(was), list(now)
        for one in list(left):
            twin = next((other for other in right if other[0] == one[0] and _key(other[1]) == _key(one[1])), None)
            if twin is not None:
                left.remove(one)
                right.remove(twin)
        pairs: list[tuple[tuple[str, Node], tuple[str, Node]]] = []
        for one in list(left):
            names = _calls(one[1])
            twin = next(
                (other for other in right if other[0] == one[0] and names and _calls(other[1]) == names),
                None,
            )
            if twin is not None:
                pairs.append((one, twin))
                left.remove(one)
                right.remove(twin)
        for one in sorted(left, key=lambda term: -len(_calls(term[1]))):
            names = _calls(one[1])
            scored = [
                (len(names & _calls(other[1])) / len(names | _calls(other[1])), at)
                for at, other in enumerate(right)
                if other[0] == one[0] and names and names & _calls(other[1])
            ]
            if scored and max(scored)[0] >= 0.5:
                twin = right[max(scored)[1]]
                pairs.append((one, twin))
                left.remove(one)
                right.remove(twin)
        if len(left) == len(right) and all(
            one[0] == other[0] and not _calls(one[1]) and not _calls(other[1])
            for one, other in zip(left, right, strict=True)
        ):
            pairs += list(zip(left, right, strict=True))
            left, right = [], []
        for (op, old), (_, new) in pairs:
            inner = sign * (-1 if op in ("-", "/") else 1)
            edits = self.node(old, new, where, False, inner)
            found += self.factor(op, old, new, edits, inner, where)
        for op, node in left:
            found.append(self.term("removed", op, node, where))
        for op, node in right:
            found.append(self.term("added", op, node, where))
        return _cancelled(found)


