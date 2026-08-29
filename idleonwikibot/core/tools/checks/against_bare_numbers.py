"""Does the rendered rule still do the arithmetic the bundle's bytes do?

:mod:`core.tools.checks.against_bare` asks whether anything the game *names* is missing --
a bonus function, a save read, a string key -- and says outright that numbers
are a different question, because the rewriter is meant to fold ``0 | x`` into
``floor(x)``. This module asks that different question.

Numbers are where a logic error hides without leaving a name behind. A dropped
``- 25``, a ``/ 100`` that went, a bound that came back one short: every one of
those keeps every call and every read the branch had, so the other checker
passes and the page is still wrong. Nothing here is about how the rule reads.

Every numeric literal is taken off the parse tree of *that branch* and looked
for in *that branch's* rendered text, so a number is not excused by appearing
in another rule. What survives the allow-list below is a candidate defect and
is printed with its rule.

**Presence, not count.** Counting them was the first attempt and it reported
111 numbers across 20 rules, every one of which was a repeated read the page
now names once: `WeeklyBoss.TaskQTY` spells `save.OptionsListAccount[185]`
seventeen times in the bundle and twice on the page, so `185` came back
fifteen short while being in plain sight. The question here is whether the
arithmetic is still on the page, and a number that appears is on the page.
"""

from __future__ import annotations

import collections
import re
from decimal import Decimal, InvalidOperation

from tree_sitter import Node

from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.report import Decipherer

#: Numbers the rewriter is *meant* to consume, by a decision recorded against
#: each. Counted separately rather than ignored, so a run can still say how
#: often each fired and a change in that count is visible.
#:
#: ``0``   -- `0 | x` is the compiler's integer cast and becomes `floor(x)`;
#:            `x + 0` is an identity; `for (i = 0; …)` becomes `range(N)`.
#: ``1``   -- `x * 1` is an identity, and `i <= N` becomes `range(N + 1)`,
#:            which *adds* a 1 rather than dropping one.
#: ``-1``  -- `-1 != x.indexOf(y)` is a membership test and becomes `y in x`.
FOLDED = frozenset({"0", "1", "-1"})

#: An annotation's prose, which carries the game's own text and its own digits:
#: ``Talent(1, 22 = CHACHING!)``. The argument before the ``=`` is the real
#: number and is kept; the label after it is dropped before matching, so a
#: number that survives only because it appears inside a label is still
#: reported.
_LABEL = re.compile(r"(?<=[\[(])\s*(-?\d+(?:\.\d+)?)\s*=\s*[^,)\]]*")

#: A number as the page writes it. Bare, so `_GenINFO[107]` and `1.02` both
#: count, and a sign glued on by :mod:`logic.tokens` comes with it.
_NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def walk(node: Node):  # type: ignore[no-untyped-def]
    yield node
    for child in node.children:
        yield from walk(child)


def normalised(text: str) -> str:
    """One number as both sides spell it.

    The bundle writes ``.37`` where the page writes ``0.37``, and ``1e3`` where
    the page writes ``1000``. Comparing the text of the two would report every
    one of those as a loss, which is the noise this has to stay clear of.

    Expanded exactly, the same way :func:`logic.rewrite_base.plain_number`
    expands it. Rounding here would hide exactly the defect this looks for.
    """
    try:
        expanded = format(Decimal(text), "f")
    except (InvalidOperation, ValueError):
        return text
    if "." in expanded:
        expanded = expanded.rstrip("0").rstrip(".")
    return expanded or text


def wanted(body: Node, source: bytes) -> collections.Counter[str]:
    """Every numeric literal one branch really has, signed as it is written."""
    found: collections.Counter[str] = collections.Counter()
    for node in walk(body):
        if node.type != "number":
            continue
        text = source[node.start_byte : node.end_byte].decode("utf-8", "replace")
        parent = node.parent
        negated = (
            parent is not None
            and parent.type == "unary_expression"
            and source[parent.start_byte : parent.start_byte + 1] == b"-"
        )
        found[normalised(f"-{text}" if negated else text)] += 1
    return found


def shown(rendered: str) -> collections.Counter[str]:
    """Every numeric literal the page shows, with annotation prose removed."""
    bare = _LABEL.sub(lambda match: match.group(1), rendered)
    return collections.Counter(
        normalised(one) for one in _NUMBER.findall(bare)
    )


def main() -> int:
    source = load_bundle().data
    decipherer = Decipherer("1.20b", source)
    missing: collections.Counter[str] = collections.Counter()
    folded: collections.Counter[str] = collections.Counter()
    examples: dict[str, list[str]] = collections.defaultdict(list)
    checked = affected = 0
    for function, _count in decipherer.names():
        for branch in decipherer.keys(function):
            rendered = decipherer.decipher(function, branch.key).formula
            checked += 1
            short = set(wanted(branch.body, source)) - set(shown(rendered))
            if not short:
                continue
            interesting = False
            for number in short:
                if number in FOLDED:
                    folded[number] += 1
                    continue
                missing[number] += 1
                interesting = True
                if len(examples[number]) < 4:
                    examples[number].append(f"{function}.{branch.key}")
            affected += interesting
    print(f"{checked} rules compared against the bundle's own bytes")
    print(f"  {sum(folded.values()):5}  numbers the rewriter is meant to consume")
    for number, count in folded.most_common():
        print(f"           {number!r}: {count}")
    print(f"  {sum(missing.values()):5}  other numbers missing from the page, "
          f"across {affected} rules")
    for number, count in missing.most_common(12):
        print(f"           {number!r}: {count}  e.g. {', '.join(examples[number])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
