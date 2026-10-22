"""Compare two versions of a rule by its structure, not its token stream.

The token matcher in :mod:`diff.logic` reads a rule as a flat run of tokens, so
anything structural defeats it: a term appended to the tail of a right-nested
sum moves every closing bracket after it, a condition split into branches
reads as a run of half-statements, and a new gate around a whole expression is
an unbalanced ``if … then``. None of those is a change without a reading.

Here each side is parsed into statements -- an ``if``/``elif``/``else`` chain,
a ``return``, an assignment -- and each statement's expression into a tree.
Sums and products are flattened, so the brackets the compiler nests them in do
not matter, and their terms are matched by the game calls they name. What comes
back is the same :class:`logic.TermEdit` list the token route produces, each
edit a whole term, a whole branch or a whole gate.

**A rewrite is not a term change.** A statement whose whole expression was
replaced by an unrelated one comes back as None, and the rule is shown whole.

The rules of the reading:

* An if/elif chain is compared case by case: a condition joined with ``or`` is
  split into its cases, and a case whose result changed is named by its
  condition.
* A retuned constant is read in its term. A call whose rule returns only 0 or
  1 is a switch, so ``(1 + 20 * X)`` is a factor of 21 when it is on; any other
  input makes the constant a rate per unit. A larger result is a buff, except
  in a rule whose result is a cost, requirement or time, where it is a nerf.
* Game text is the call's own annotation (``EtcBonus("108" = % RESEARCH
  EXP)``). Where the text states a multiplier, the reading says whether the
  code now matches it.
* A call to a rule that is new in the same patch has that rule's body read
  beside it.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from functools import cache
from typing import TYPE_CHECKING

from idleonwikibot.core.diff import reading
from idleonwikibot.core.diff.canonical import mask
from idleonwikibot.core.diff.reading import (
    Binary,
    Call,
    Literal,
    Negated,
    Node,
    NotAFragment,
    Number,
    Reference,
)
from idleonwikibot.core.logic.tokens import _render, _tokens
from idleonwikibot.repos.overrides import load

if TYPE_CHECKING:
    from idleonwikibot.core.diff.logic import TermEdit

#: Rule names whose result the player wants smaller: a cost, a requirement, a
#: time. Matched as whole words of the camel-cased name.
_LOWER_IS_BETTER = re.compile(r"Cost|REQ|Req|Time|ToNext")

#: A multiplier the game's text states, `1.20X CLASS EXP`.
_STATED_FACTOR = re.compile(r"(\d+(?:\.\d+)?)\s*X\b")


@dataclass(frozen=True)
class Context:
    """What a rule's reading needs from outside the rule itself."""

    #: The new version's rules, by `Function.rule` name, for switch detection.
    rules: Mapping[str, str] = field(default_factory=dict)
    #: Rules new in this patch, whose bodies are read beside a call to them.
    fresh: frozenset[str] = frozenset()
    #: The rule being read, whose name says which way is better.
    rule: str = ""


@dataclass(frozen=True, slots=True)
class Choice(Node):
    """An inline conditional, ``if <condition> then <a> else <b>``.

    The condition is the build's own text and is compared, never taken apart:
    it names the case, and that is all a reading needs of it.
    """

    condition: str
    then: Node
    otherwise: Node


class _Parser(reading._Parser):
    """The fragment parser, with nested inline conditionals at the top level."""

    def full(self) -> Node:
        if self.peek() != "if":
            return self.condition()
        self.take()
        start, depth = self.at, 0
        while True:
            token = self.peek()
            if token is None:
                raise NotAFragment("a conditional with no `then`")
            if token in "([":
                depth += 1
            elif token in ")]":
                depth -= 1
            elif token == "then" and depth == 0:
                break
            self.take()
        condition = _render(self.tokens[start : self.at])
        self.take()
        then = self.full()
        self.expect("else")
        return Choice(condition, then, self.full())


def expression(text: str) -> Node | None:
    """One statement's expression as a tree, or None where it does not parse."""
    tokens = _tokens(text)
    if not tokens:
        return None
    parser = _Parser(tokens)
    try:
        node = parser.full()
    except (NotAFragment, IndexError):
        return None
    return node if parser.at == len(tokens) else None


# ----------------------------------------------------------------------
# statements


@dataclass(frozen=True)
class Case:
    """One arm of an if/elif chain; an ``else`` arm has no condition."""

    condition: str
    body: tuple[Statement, ...]


@dataclass(frozen=True)
class Statement:
    """One line of a rule, or one if/elif chain with its bodies."""

    #: ``return``, ``assign``, ``chain`` or ``line`` (anything else, kept whole).
    kind: str
    text: str
    target: str = ""
    expr: str = ""
    cases: tuple[Case, ...] = ()

    @property
    def key(self) -> str:
        """What aligns this statement with its counterpart in the other build."""
        if self.kind == "return":
            return "return"
        if self.kind == "assign":
            return "=" + self.target
        if self.kind == "chain":
            return "chain"
        if self.kind == "block":
            return "block " + _canonical(self.text)
        return _canonical(self.text)


_ASSIGN = re.compile(r"^([\w.\[\]\"]+) = (?!=)(.+)$")
_HEAD = re.compile(r"^(if|elif) (.+):$")
#: The rewriter's note after a loop header, `# walks save.FarmUpg[20..99]`.
_COMMENT = re.compile(r"\s+# .*$")


def statements(rule: str) -> tuple[Statement, ...]:
    """A rule's lines as statements, nested by indentation."""
    lines = [line for line in rule.splitlines() if line.strip()]
    found, _ = _block(lines, 0, _indent(lines[0]) if lines else 0)
    return found


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def _block(lines: list[str], at: int, depth: int) -> tuple[tuple[Statement, ...], int]:
    found: list[Statement] = []
    while at < len(lines) and _indent(lines[at]) >= depth:
        line, level = lines[at].strip(), _indent(lines[at])
        if _HEAD.match(line) and line.startswith("if "):
            cases: list[Case] = []
            while at < len(lines) and _indent(lines[at]) == level:
                head = lines[at].strip()
                matched = _HEAD.match(head)
                if matched and (matched.group(1) == "elif" or not cases):
                    condition = matched.group(2)
                elif head == "else:" and cases:
                    condition = ""
                else:
                    break
                body, at = _body(lines, at + 1, level)
                cases.append(Case(condition, body))
                if not condition:
                    break
            text = "\n".join(case.condition for case in cases)
            found.append(Statement("chain", text, cases=tuple(cases)))
            continue
        header = _COMMENT.sub("", line)
        if header.endswith(":"):
            # A loop or any other block: its header aligns it, its body is
            # compared statement by statement.
            body, at = _body(lines, at + 1, level)
            found.append(Statement("block", header, cases=(Case(header, body),)))
            continue
        if line.startswith("return "):
            found.append(Statement("return", line, expr=line.removeprefix("return ")))
        elif (assigned := _ASSIGN.match(line)) is not None:
            found.append(
                Statement("assign", line, target=assigned.group(1), expr=assigned.group(2))
            )
        else:
            found.append(Statement("line", line))
        at += 1
    return tuple(found), at


def _body(lines: list[str], at: int, depth: int) -> tuple[tuple[Statement, ...], int]:
    if at < len(lines) and _indent(lines[at]) > depth:
        return _block(lines, at, _indent(lines[at]))
    return (), at


def _canonical(text: str) -> str:
    """Text as the comparison sees it: compiler temporaries masked, and the
    annotator's names dropped (`Research[52 = MenagerieMissionTexts]` is
    `Research[52]`), since a name the annotator learned is not a game change."""
    kept: list[str] = []
    skipping = 0
    for token in _tokens(text):
        if skipping:
            if token in "([":
                skipping += 1
            elif token in ")]":
                skipping -= 1
                if skipping == 0:
                    kept.append(token)
            continue
        if token == "=" and kept and kept[-1] not in ("(", "[", ",") and _open(kept):
            skipping = 1
            continue
        kept.append(mask(token))
    return " ".join(kept)


def _open(tokens: list[str]) -> bool:
    """Whether the tokens so far leave a bracket open: an `=` inside one is
    the annotator's, never an assignment."""
    depth = 0
    for token in tokens:
        if token in "([":
            depth += 1
        elif token in ")]":
            depth -= 1
    return depth > 0


# ----------------------------------------------------------------------
# reading a change


class _Rewrite(Exception):
    """The change is a rewrite rather than an edit, so the rule is shown whole."""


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


class _Reader:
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

    def gate(self, a: Node, b: Node, where: str) -> list[TermEdit] | None:
        """A whole expression newly behind a condition, or no longer behind one."""
        if isinstance(b, Choice):
            if _key(b.then) == _key(a):
                said = f"a gate: only when `{b.condition}`; otherwise `{_text(b.otherwise)}`"
            elif _key(b.otherwise) == _key(a):
                said = f"a case: when `{b.condition}`, `{_text(b.then)}` instead"
            else:
                return None
            return [self.told("added", "", f"if {b.condition} then", said + _in(where))]
        if isinstance(a, Choice):
            if _key(a.then) == _key(b):
                said = f"the gate on `{a.condition}` (it gave `{_text(a.otherwise)}` otherwise)"
            elif _key(a.otherwise) == _key(b):
                said = f"the case for `{a.condition}` (it gave `{_text(a.then)}`)"
            else:
                return None
            return [self.told("removed", f"if {a.condition} then", "", said + _in(where))]
        return None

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

    def term(self, kind: str, op: str, node: Node, where: str) -> TermEdit:

        text = f"{op} {_ranked(node, 3 if op in ('*', '/') else 2)}"
        said = self.switched(op, node) or reading.read(text)
        if said is None and isinstance(node, Number):
            said = f"a constant, {op} {node.text}"
        notes = self.fresh_calls(node)
        told = None
        if said is not None:
            told = said + _in(where) + notes
        elif notes or where:
            told = f"`{reading.tidy(text)}`" + _in(where) + notes
        return _sided(kind, text, told or "")

    def switched(self, op: str, node: Node) -> str | None:
        """A term on a switch, read as what it does when the switch is on."""
        shape = _scaled(node)
        if shape is None and isinstance(node, Binary) and node.operator == "+" and _is_number(node.left, 1.0):
            shape = True, 1.0, node.right
        if shape is None or not self.switch(shape[2]):
            return None
        one, constant, switch = shape
        if one and op == "*":
            said = f"`{_text(switch)}`, a factor of ×{_number(1 + constant)} when on"
            return said + _stated(switch, 1 + constant)
        if not one and op in ("+", "-"):
            verb = "adding" if op == "+" else "taking away"
            return f"`{_text(switch)}`, {verb} {_number(constant)} when on" + _stated(switch, None)
        return None

    def replaced(self, a: Node, b: Node, where: str, root: bool) -> TermEdit:
        leaves = (Number, Reference, Literal)
        if root and not (isinstance(a, leaves) and isinstance(b, leaves)):
            raise _Rewrite
        before, after = _text(a), _text(b)
        said = reading.retuned(before, after) or reading.moved(before, after)
        if said is None and isinstance(a, Literal) and isinstance(b, Literal):
            said = f"a value, {before} becomes {after}"
        if said is None and _calls(a) and _calls(a) == _calls(b):
            names = _listed(sorted(_calls(a)))
            was, now = reading.read(f"* {before}"), reading.read(f"* {after}")
            if was and now and was.startswith(names + ", ") and now.startswith(names + ", "):
                said = (f"{names}, no longer {was.removeprefix(names + ', ')}; "
                        f"now {now.removeprefix(names + ', ')}")
        return self.told("retuned", before, after, (said + _in(where)) if said else "")

    def factor(
        self, op: str, old: Node, new: Node, found: list[TermEdit], sign: int, where: str
    ) -> list[TermEdit]:
        """A constant retuned inside one term, read as what the term now does."""
        if len(found) != 1 or found[0].kind != "retuned":
            return found
        was, now = _scaled(old), _scaled(new)
        if was is None or now is None:
            return found
        (one_old, c_old, x_old), (one_new, c_new, x_new) = was, now
        if one_old != one_new or _key(x_old) != _key(x_new):
            return found
        constant = reading.retuned(_number(c_old), _number(c_new))
        if constant is None:
            return found
        switch = self.switch(x_new)
        if one_new and switch and op in ("*", "/"):
            before, after = 1 + c_old, 1 + c_new
            said = f"{constant}: the factor is ×{_number(before)} → ×{_number(after)} when `{_text(x_new)}` is on"
        elif switch and not one_new:
            before, after = c_old, c_new
            said = f"{constant}: it adds {_number(c_old)} → {_number(c_new)} when `{_text(x_new)}` is on"
        else:
            before, after = c_old, c_new
            said = f"{constant}: the rate is {_number(c_old)} → {_number(c_new)} per unit of `{_text(x_new)}`"
        said += self.verdict(before, after, sign)
        said += _stated(x_new, 1 + c_new if one_new and switch else None)
        return [self.told("retuned", found[0].before, found[0].after, said + _in(where))]

    def verdict(self, before: float, after: float, sign: int) -> str:
        if sign == 0 or before == after:
            return ""
        better = (after > before) == (sign > 0)
        if self.lower_is_better:
            better = not better
        return ", a buff" if better else ", a nerf"

    def switch(self, node: Node) -> bool:
        """Whether every call in a node is a rule that returns only 0 or 1."""
        found = reading.references(node)
        return bool(found) and all(_is_switch(self.context.rules.get(_rule_name(one), "")) for one in found)

    def fresh_calls(self, node: Node) -> str:
        notes = []
        for one in reading.references(node):
            name = _rule_name(one)
            if name in self.context.fresh:
                body = reading.tidy(" ".join(self.context.rules.get(name, "").split()))
                notes.append(f"; `{name}` is new in this patch: `{body}`")
        return "".join(notes)

    def told(self, kind: str, before: str, after: str, said: str) -> TermEdit:
        from idleonwikibot.core.diff.logic import TermEdit

        return TermEdit(kind, before, after, told=said)


# ----------------------------------------------------------------------
# helpers


def _cases(cases: tuple[Case, ...]) -> dict[str, tuple[str, tuple[Statement, ...]]]:
    """Each atomic case of a chain, a condition joined with `or` split up,
    keyed by its canonical text and holding the text as written and its body."""
    found: dict[str, tuple[str, tuple[Statement, ...]]] = {}
    for case in cases:
        for atom in _atoms(case.condition):
            found.setdefault(_canonical(atom), (atom, case.body))
    return found


def _atoms(condition: str) -> list[str]:
    if not condition:
        return [""]
    tokens, depth, parts, start = _tokens(condition), 0, [], 0
    for at, token in enumerate(tokens):
        if token in "([":
            depth += 1
        elif token in ")]":
            depth -= 1
        elif token == "or" and depth == 0:
            parts.append(_render(tokens[start:at]))
            start = at + 1
    parts.append(_render(tokens[start:]))
    return parts


def _same_body(a: tuple[Statement, ...], b: tuple[Statement, ...]) -> bool:
    return [_canonical(one.text) for one in _flat(a)] == [_canonical(one.text) for one in _flat(b)]


def _flat(body: tuple[Statement, ...]) -> list[Statement]:
    found: list[Statement] = []
    for one in body:
        found.append(one)
        for case in one.cases:
            found += _flat(case.body)
    return found


def _addends(node: Node) -> list[tuple[str, Node]]:
    return _signed(node, "+")


def _signed(node: Node, sign: str) -> list[tuple[str, Node]]:
    if isinstance(node, Binary) and node.operator in ("+", "-"):
        right = sign if node.operator == "+" else ("-" if sign == "+" else "+")
        return _signed(node.left, sign) + _signed(node.right, right)
    return [(sign, node)]


def _factors(node: Node, op: str = "*", spine: bool = True) -> list[tuple[str, Node]]:
    """A product's factors. A `/` splits only along the left spine: the
    right of a `*` holding `b / c` is the one factor `(b / c)`."""
    if isinstance(node, Binary) and node.operator == "*":
        return _factors(node.left, op, spine) + _factors(node.right, "*", False)
    if isinstance(node, Binary) and node.operator == "/" and spine:
        return _factors(node.left, op, spine) + [("/", node.right)]
    return [(op, node)]


def _sided(kind: str, text: str, told: str) -> TermEdit:
    """An edit whose fragment sits on the side its kind says: removed before, added after."""
    from idleonwikibot.core.diff.logic import TermEdit

    if kind == "removed":
        return TermEdit(kind, before=text, told=told)
    return TermEdit(kind, after=text, told=told)


def _wrapper(outer: Node, inner: Node) -> tuple[str, Node] | None:
    """What `outer` does to the expression it holds, and that expression.

    `round(x)` is a rounding of `x`; `max(1, x)` a floor of 1 on it, `min(15, x)`
    a cap of 15. None where `outer` is no such wrapper, or where `inner` is the
    same kind of call (a `floor` that became a `ceil` is a retune, not a wrap).
    """
    if not isinstance(outer, Call) or outer.name not in reading.ARITHMETIC:
        return None
    if isinstance(inner, Call) and (
        inner.name == outer.name
        or {inner.name, outer.name} <= {"floor", "ceil", "round"}
    ):
        return None
    if len(outer.args) == 1:
        return f"`{outer.name}`", outer.args[0]
    if outer.name in ("max", "min") and len(outer.args) == 2:
        first, second = outer.args
        bound, held = (first, second) if isinstance(first, Number) else (second, first)
        if isinstance(bound, Number) and not isinstance(held, Number):
            kind = "a floor" if outer.name == "max" else "a cap"
            return f"{kind} of {bound.text}", held
    return None


def _cancelled(found: list[TermEdit]) -> list[TermEdit]:
    """Drop a term reported removed and added unchanged: it only moved
    between levels of the same product or sum."""
    out = list(found)
    for one in found:
        if one.kind != "removed" or one not in out:
            continue
        twin = next((other for other in out if other.kind == "added" and other.after == one.before), None)
        if twin is not None:
            out.remove(one)
            out.remove(twin)
    return out


def _keeps_sign(call: str, at: int) -> bool:
    """Whether a larger argument makes a larger result: `max`, `min`, `pow`'s base."""
    return call in ("max", "min", "floor", "round", "ceil") or (call == "pow" and at == 0)


def _calls(node: Node) -> frozenset[str]:
    return frozenset(one.describe() for one in reading.references(node))


def _key(node: Node) -> str:
    return _canonical(_text(node))


def _text(node: Node) -> str:
    if isinstance(node, Choice):
        return f"if {node.condition} then {_text(node.then)} else {_text(node.otherwise)}"
    if isinstance(node, Binary) and node.operator not in reading.PRECEDENCE:
        return f"{_text(node.left)} {node.operator} {_text(node.right)}"
    if isinstance(node, Call):
        return f"{node.name}({', '.join(_text(arg) for arg in node.args)})"
    if isinstance(node, Binary):
        rank = reading.PRECEDENCE[node.operator]
        return f"{_ranked(node.left, rank)} {node.operator} {_ranked(node.right, rank + 1)}"
    if isinstance(node, Negated):
        return "-" + _ranked(node.inner, 3)
    return reading.render(node)


def _ranked(node: Node, rank: int) -> str:
    text = _text(node)
    if isinstance(node, Choice) or (
        isinstance(node, Binary) and reading.PRECEDENCE.get(node.operator, 0) < rank
    ):
        return f"({text})"
    return text


def _scaled(node: Node) -> tuple[bool, float, Node] | None:
    """`1 + c * X` or `c * X` (either way round) as (has the 1, c, X)."""
    one = False
    if isinstance(node, Binary) and node.operator == "+" and _is_number(node.left, 1.0):
        one, node = True, node.right
    if isinstance(node, Binary) and node.operator == "*":
        if isinstance(node.left, Number) and not isinstance(node.right, Number):
            return one, float(node.left.text), node.right
        if isinstance(node.right, Number) and not isinstance(node.left, Number):
            return one, float(node.right.text), node.left
    return None


def _is_number(node: Node, value: float) -> bool:
    return isinstance(node, Number) and float(node.text) == value


def _number(value: float) -> str:
    return f"{value:.10g}"


def _rule_name(ref: Reference) -> str:
    """The rule a call runs: `Breeding("PetArenaCrucBonus", ...)` is `Breeding.PetArenaCrucBonus`."""
    first = ref.args.split(",", 1)[0].strip()
    if first.startswith('"') and first.endswith('"') and len(first) > 1:
        return f"{ref.name}.{first.strip(chr(34))}"
    return f"{ref.name}.{ref.name}"


@cache
def _is_switch(rule: str) -> bool:
    """Whether a rule's whole body is `return if … then 1 else 0` (or 0 / 1)."""
    body = statements(rule)
    if len(body) != 1 or body[0].kind != "return":
        return False
    node = expression(body[0].expr)
    return (
        isinstance(node, Choice)
        and isinstance(node.then, Number)
        and isinstance(node.otherwise, Number)
        and {float(node.then.text), float(node.otherwise.text)} == {0.0, 1.0}
    )


def _stated(node: Node, factor: float | None) -> str:
    """The game's own text for the term, and whether the code matches it."""
    for one in reading.references(node):
        resolved = one.annotation
        if resolved is None:
            continue
        # The annotation ends at its argument; the annotator keeps commas out.
        text = resolved[1].split(",")[0].strip()
        said = f'; the game\'s text: "{text}"'
        stated = _STATED_FACTOR.search(text)
        if stated is not None and factor is not None:
            matches = abs(float(stated.group(1)) - factor) < 1e-9
            said += ", which the code now matches" if matches else ", which the code does not match"
        return said
    return ""


@cache
def _declared_lower() -> frozenset[str]:
    """Rules declared to want a smaller result, beyond what their name says."""
    try:
        return frozenset(load("rule_directions").get("lower_is_better", []))
    except FileNotFoundError:
        return frozenset()


def _in(where: str) -> str:
    return f", in {where}" if where else ""


def _joined(where: str, more: str) -> str:
    return f"{where}, {more}" if where else more


def _listed(names: list[str]) -> str:
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + f" and {names[-1]}"

