"""A rule's text read into what the comparison works on: statements, cases and the choices inside expressions, each in a canonical form."""

from __future__ import annotations

import re
from dataclasses import dataclass

from idleonwikibot.core.diff import fragment_parser
from idleonwikibot.core.diff.canonical import mask
from idleonwikibot.core.diff.fragment_nodes import Node, NotAFragment
from idleonwikibot.core.logic.tokens import _render, _tokens


@dataclass(frozen=True, slots=True)
class Choice(Node):
    """An inline conditional, ``if <condition> then <a> else <b>``.

    The condition is the build's own text and is compared, never taken apart:
    it names the case, and that is all a reading needs of it.
    """

    condition: str
    then: Node
    otherwise: Node


class _Parser(fragment_parser._Parser):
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
