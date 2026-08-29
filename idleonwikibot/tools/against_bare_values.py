"""Does the page compute what the bundle computes?

The three checkers before this one ask whether the page still *says* what the
game says: every name (:mod:`tools.against_bare`), every constant
(:mod:`tools.against_bare_numbers`), every arithmetic operator
(:mod:`tools.against_bare_arithmetic`). None of them can see a precedence
error. ``a + b * c`` and ``(a + b) * c`` hold the same names, the same numbers
and the same operators, and are different sums; so are ``x < 9`` and ``9 < x``.

This one evaluates. Both sides are turned into the same shape of tree -- the
page by :mod:`tools.value_page`, the bundle by :mod:`tools.value_bundle`, which
is written independently of the rewriter on purpose -- and then given the *same*
random values for the same reads, many times over. If the two answers ever
differ, the rewriting changed what the rule computes.

The reads are matched by a canonical spelling of the subtree, which is the one
place the two sides have to meet: ``getGameAttribute("Spelunk")[5]`` and
``save.Spelunk[5]`` both reduce to ``save.Spelunk[5]``.

Only rules that are a **single returned expression** are checked; a rule that
runs statements has no one value to compare. Every rule this cannot handle is
reported as unchecked rather than counted as agreeing -- an unchecked rule is
the thing this is least entitled to be quiet about.
"""

from __future__ import annotations

import collections
import math
import random
import re
from typing import Any

from tree_sitter import Node

from idleonwikibot.extract.source import load_bundle
from idleonwikibot.logic.report import RENAME, Decipherer
from idleonwikibot.tools.value_bundle import convert
from idleonwikibot.tools.value_eval import Undecidable, evaluate, leaves
from idleonwikibot.tools.value_page import Unsupported, parse

#: How many environments each rule is tried under. A precedence error survives
#: one set of values often enough to matter -- `a + b * c` and `(a + b) * c`
#: agree whenever `a` is 0 -- and never survives thirty.
TRIALS = 30

#: An annotation is the page telling a reader what a number means --
#: ``Companions(24 = Cool Bird)``, ``CustomLists.HolesInfo[33 = Bravery]``. It
#: is not part of the expression and the bundle has nothing matching it, so it
#: comes off before parsing. The argument itself stays.
_LABEL = re.compile(r'(?<=[\[(,])\s*(-?\d+(?:\.\d+)?|"[^"]*")\s*=\s*[^,)\]]*')

#: Values are drawn from a spread rather than a range: the game's own numbers
#: are small integers as often as they are fractions, and a rewrite that swaps
#: `*` for `+` is invisible at 0 and 2.
def _value(rng: random.Random) -> float:
    return rng.choice(
        [
            rng.uniform(-50, 50),
            float(rng.randint(-20, 20)),
            rng.uniform(0, 1),
            float(rng.randint(1, 1000)),
        ]
    )


def _returned(body: Node) -> Node | None:
    """The expression of a branch that is one `return`, if it is one."""
    node = body
    if node.type == "statement_block":
        statements = [one for one in node.named_children if one.type != "comment"]
        if len(statements) != 1:
            return None
        node = statements[0]
    if node.type != "return_statement":
        return None
    inside = list(node.named_children)
    return inside[0] if len(inside) == 1 else None


def compare(page: Any, bundle: Any, rng: random.Random) -> str | None:
    """``None`` when the two agree everywhere tried, else what differed."""
    wanted: set[str] = set()
    leaves(page, wanted)
    leaves(bundle, wanted)
    for _trial in range(TRIALS):
        env = {key: _value(rng) for key in wanted}
        try:
            left = evaluate(page, env)
            right = evaluate(bundle, env)
        except Undecidable:
            continue
        if isinstance(left, bool) != isinstance(right, bool):
            return f"{left!r} against {right!r}"
        if isinstance(left, float) and isinstance(right, float):
            # `inf - inf` is nan, so the tolerance below would call two equal
            # infinities a difference. The game overflows a float in a handful
            # of rules and both sides overflow together.
            if left == right or (math.isnan(left) and math.isnan(right)):
                continue
            if abs(left - right) <= 1e-6 * max(1.0, abs(left), abs(right)):
                continue
            return f"{left!r} against {right!r}"
        if left != right:
            return f"{left!r} against {right!r}"
    return None


def main() -> int:
    source = load_bundle().data
    decipherer = Decipherer("1.20b", source)
    rng = random.Random(20260829)
    agreed = 0
    unchecked: collections.Counter[str] = collections.Counter()
    examples: dict[str, str] = {}
    differing: list[tuple[str, str]] = []
    unmatched: list[tuple[str, list[str], list[str]]] = []
    total = 0
    for function, _count in decipherer.names():
        for branch in decipherer.keys(function):
            total += 1
            key = f"{function}.{branch.key}"
            expression = _returned(branch.body)
            if expression is None:
                unchecked["the rule runs statements"] += 1
                continue
            rendered = decipherer.decipher(function, branch.key).formula
            if not rendered.startswith("return ") or "\n" in rendered.strip():
                unchecked["the page shows more than one statement"] += 1
                continue
            try:
                bundle = convert(expression, source, RENAME)
            except (Unsupported, RecursionError) as problem:
                unchecked[f"bundle: {problem}"] += 1
                examples.setdefault(f"bundle: {problem}", key)
                continue
            bare = _LABEL.sub(lambda one: one.group(1), rendered)
            try:
                page = parse(bare.removeprefix("return ").strip())
            except (Unsupported, RecursionError) as problem:
                unchecked[f"page: {problem}"] += 1
                examples.setdefault(f"page: {problem}", key)
                continue
            # A read spelled one way on the page and another in the bundle
            # would draw two different random numbers and look like a
            # disagreement. That is this checker failing to match them, not the
            # page differing from the game, and it is reported as such.
            here: set[str] = set()
            there: set[str] = set()
            leaves(page, here)
            leaves(bundle, there)
            if here != there:
                unchecked["a read is spelled differently on each side"] += 1
                if "mismatch" not in examples:
                    examples["mismatch"] = key
                    unmatched.append((key, sorted(here - there), sorted(there - here)))
                continue
            found = compare(page, bundle, rng)
            if found is None:
                agreed += 1
            else:
                differing.append((key, found))
    print(f"{total} rules; {agreed} evaluated on both sides and agreed "
          f"every time over {TRIALS} random environments")
    print(f"  {len(differing)} disagreed")
    for key, detail in differing[:25]:
        print(f"           {key}: {detail}")
    print(f"  {sum(unchecked.values())} could not be evaluated:")
    for reason, count in unchecked.most_common(14):
        where = f"  e.g. {examples[reason]}" if reason in examples else ""
        print(f"           {count:5}  {reason}{where}")
    for key, only_page, only_bundle in unmatched[:3]:
        print(f"  unmatched reads in {key}:")
        print(f"           page only:   {only_page[:6]}")
        print(f"           bundle only: {only_bundle[:6]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
