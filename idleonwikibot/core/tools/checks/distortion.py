"""Does the page keep every token of the game's rule and still mean something else?

Every other check here is a **drop** check or a **value** check.
:mod:`core.tools.checks.against_bare` asks whether each call, read and string
survives; :mod:`core.tools.checks.against_bare_values` runs both sides and
compares the answers. A rendering that loses nothing and changes what the
tokens mean is invisible to the first, and the second cannot be run on the 98
rules that have effects inside a condition, build an object, or never return --
so for those rules there is nothing left looking.

Two distortions are decidable without running anything, and both are asked here.

**A loop's bound.** The compiler binds an array to a temporary before the loop
and tests `t.length`. Substituting the temporary away turns that into
`len(s[k])`, and where the body rebinds `s` the page indexes an item from the
second iteration where the game indexes the map. Both sides are asked the same
question -- *does this loop's own body rebind something its bound turns on* --
and a difference is reported. **The game does this itself in one rule**
(`Ninja.GenerateItem` writes `o` and `u` inside a loop testing `o < u`), so
asking only the page would report a faithful rendering as a defect.

**A name assigned to itself.** `save.AFKtarget = save.AFKtarget` is never
something the game wrote. It comes of substituting a value into a place, and it
means nothing at all.

What this deliberately does **not** do is ask whether the page means the same as
the game in general. That is the value check, it exists, and the rules this one
is for are exactly the ones it cannot run. Scope here is what the tree settles.

A counter step is not a rebinding. `e += 1`, `r++` and `t = t + 1` are what a
loop variable is *for*, and reading them as the bound moving would report every
loop in the corpus.
"""

from __future__ import annotations

import argparse
import dataclasses
import re

from tree_sitter import Node

from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.blocks import Block, Leaf, Statement, _parse
from idleonwikibot.core.logic.report import Decipherer

#: The statements whose body runs more than once, in the bundle's own grammar.
LOOPS = frozenset(
    {"for_statement", "for_in_statement", "while_statement", "do_statement"}
)

#: A standalone identifier in this project's own rendered text. The lookbehind
#: keeps the
#: `s` of `save` and the `x` of `a.x` out.
_NAME = re.compile(r"(?<![\w.])([A-Za-z_]\w*)")

#: A name being stepped rather than rebound: `e++`, `e += 1`, `e = e + 1`. The
#: back-reference is what makes the third of those a step and not a write.
_STEP = re.compile(r"^([A-Za-z_]\w*)\s*(?:\+\+|--|[-+*/]=|= \1 [-+] )")

#: A name being written: a bare name, or one subscript deep, then a spaced `=`
#: that is not a comparison. The rewriter renders comparisons as `==` and `!=`,
#: so a lone spaced `=` is only ever an assignment.
_WRITE = re.compile(r"^([A-Za-z_]\w*)(?:\[[^=]*\])? = (?!=)")

#: A bare `X = X` anywhere in a line, including inside a comma sequence.
_SELF = re.compile(
    r"(?:^|(?<=[(,] )|(?<= and )|(?<= or ))"
    r"([\w.\[\]\"']+) = \1(?![\w.\[])"
)


@dataclasses.dataclass
class Finding:
    """One place the page says something the game's own bytes do not."""

    #: ``Function.Branch``.
    rule: str
    #: What kind of distortion, as the reader should meet it.
    kind: str
    #: The line it is on, as rendered.
    where: str
    #: What is wrong with it, in one clause.
    detail: str


def _blocks(statements: list[Statement]) -> list[Block]:
    """Every block in a rendered rule, at any depth."""
    found: list[Block] = []
    for one in statements:
        if isinstance(one, Block):
            found.append(one)
            found.extend(_blocks(one.body))
    return found


def bound_of(header: str) -> str | None:
    """The part of a loop header a reader has to trust, or ``None``.

    For a `while` that is the whole condition -- the counter inside it is
    handled by the step rule below rather than by taking the comparison apart,
    which would need to know which side is the counter. For the range idiom it
    is the bound itself.
    """
    if header.startswith("while ") and header.endswith(":"):
        return header[len("while ") : -1]
    found = re.match(r"for \w+ in range\((.*)\):$", header)
    return found.group(1) if found is not None else None


def rebound(body: list[Statement]) -> set[str]:
    """Names this body writes other than by stepping them."""
    out: set[str] = set()
    for one in body:
        text = one.text if isinstance(one, Leaf) else one.header
        if isinstance(one, Block):
            out |= rebound(one.body)
        if _STEP.match(text):
            continue
        written = _WRITE.match(text)
        if written is not None:
            out.add(written.group(1))
    return out


def page_moves(formula: str) -> list[tuple[str, str]]:
    """Every rendered loop whose bound turns on a name its body rebinds."""
    statements, _ = _parse(formula.split("\n"), 0, 0)
    found: list[tuple[str, str]] = []
    for block in _blocks(statements):
        bound = bound_of(block.header)
        if bound is None:
            continue
        moved = rebound(block.body)
        for name in sorted(set(_NAME.findall(bound))):
            if name in moved:
                found.append((block.header, name))
    return found


def bundle_moves(body: Node, source: bytes) -> set[str]:
    """The same question, asked of the game's own loops.

    Answered as a set of names rather than per loop: the page and the bundle
    cannot be matched loop for loop, because the rewriter turns one shape into
    another and the range idiom collapses two clauses into one. What can be
    said, and is enough, is whether the game moves that name under a bound of
    its own.
    """
    moved: set[str] = set()
    for node in _walk(body):
        if node.type not in LOOPS:
            continue
        condition = node.child_by_field_name("condition")
        loop_body = node.child_by_field_name("body")
        if condition is None or loop_body is None:
            continue
        mentioned = {
            _text(one, source) for one in _walk(condition) if one.type == "identifier"
        }
        for one in _walk(loop_body):
            if one.type not in ("assignment_expression", "variable_declarator"):
                continue
            slot = one.child_by_field_name("left") or one.child_by_field_name("name")
            if slot is None or slot.type != "identifier":
                continue
            name = _text(slot, source)
            if name in mentioned:
                moved.add(name)
    return moved


def self_assignments(formula: str) -> list[tuple[str, str]]:
    """Every `X = X` in a rendered rule, as the line and the name."""
    found: list[tuple[str, str]] = []
    for line in formula.split("\n"):
        for one in _SELF.finditer(line):
            found.append((line.strip(), one.group(1)))
    return found


def check(decipherer: Decipherer, source: bytes) -> list[Finding]:
    """Every rule, both questions. An empty list is the answer that is wanted."""
    findings: list[Finding] = []
    for function, _count in decipherer.names():
        for branch in decipherer.keys(function):
            rule = f"{function}.{branch.key}"
            formula = decipherer.decipher(function, branch.key).formula
            moves = page_moves(formula)
            if moves:
                theirs = bundle_moves(branch.body, source)
                for header, name in moves:
                    if name in theirs:
                        continue
                    findings.append(
                        Finding(
                            rule,
                            "a loop bound the body moves",
                            header,
                            f"turns on `{name}`, which the body rebinds; "
                            f"the game's own loop does not",
                        )
                    )
            for line, name in self_assignments(formula):
                findings.append(
                    Finding(
                        rule,
                        "a name assigned to itself",
                        line,
                        f"`{name}` is written its own value, which says nothing",
                    )
                )
    return findings


def _walk(node: Node) -> list[Node]:
    out = [node]
    at = 0
    while at < len(out):
        out.extend(out[at].children)
        at += 1
    return out


def _text(node: Node, source: bytes) -> str:
    return source[node.start_byte : node.end_byte].decode("utf-8", "replace")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20c", help="Which build's sections.")
    arguments = parser.parse_args()

    source = load_bundle().data
    decipherer = Decipherer(arguments.version, source)
    total = sum(len(decipherer.keys(name)) for name, _count in decipherer.names())
    findings = check(decipherer, source)

    print(f"{total} rules read for a rendering that keeps every token and moves")
    for kind in ("a loop bound the body moves", "a name assigned to itself"):
        here = [one for one in findings if one.kind == kind]
        print(f"  {len(here):5}  {kind}")
        for one in here[:20]:
            print(f"           {one.rule}: {one.where}")
            print(f"           {' ' * len(one.rule)}  {one.detail}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
