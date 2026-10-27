"""Does the page compute what the bundle computes?

The three checkers before this one ask whether the page still *says* what the
game says: every name (:mod:`core.tools.checks.against_bare`), every constant
(:mod:`core.tools.checks.against_bare_numbers`), every arithmetic operator
(:mod:`core.tools.checks.against_bare_arithmetic`). None of them can see a precedence
error. ``a + b * c`` and ``(a + b) * c`` hold the same names, the same numbers
and the same operators, and are different sums; so are ``x < 9`` and ``9 < x``.

This one evaluates. Both sides are turned into the same shape of tree -- the
page by :mod:`core.tools.checks.value_page`, the bundle by :mod:`core.tools.checks.value_bundle`, which
is written independently of the rewriter on purpose -- and then given the *same*
random values for the same reads, many times over. If the two answers ever
differ, the rewriting changed what the rule computes.

The reads are matched by a canonical spelling of the subtree, which is the one
place the two sides have to meet: ``getGameAttribute("Spelunk")[5]`` and
``save.Spelunk[5]`` both reduce to ``save.Spelunk[5]``.

A rule that *runs statements* is checked too: both sides are converted to the
small statement language of :mod:`core.tools.checks.statements` and run.
That needs three things an expression did not -- an order of execution, a place
to put an assignment, and a bound a loop terminates on -- and the last is why a
real cloud save can be handed in with ``--saves``. A loop over
``len(save.Compass[3])`` walks the real list, not a made-up one.

Every rule this cannot handle is reported as unchecked rather than counted as
agreeing -- an unchecked rule is the thing this is least entitled to be quiet
about, and the count of them is the honest measure of the coverage.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import math
import random
import re
from pathlib import Path
from typing import Any

from tree_sitter import Node

from idleonwikibot import paths
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.report import RENAME, Decipherer
from idleonwikibot.core.save.evidence import newest_save
from idleonwikibot.core.save.state import SaveState
from idleonwikibot.core.tools.checks.statement_bundle import read as bundle_statements
from idleonwikibot.core.tools.checks.statement_page import read as page_statements
from idleonwikibot.core.tools.checks.statements import Budget, Draws, Store, run
from idleonwikibot.core.tools.checks.value_bundle import Names, convert, engine_classes
from idleonwikibot.core.tools.checks.value_eval import Undecidable, evaluate, leaves
from idleonwikibot.core.tools.checks.value_page import Unsupported, parse
from idleonwikibot.repos._core.version import Version

#: How many environments each rule is tried under. A precedence error survives
#: one set of values often enough to matter -- `a + b * c` and `(a + b) * c`
#: agree whenever `a` is 0 -- and never survives thirty.
TRIALS = 30

#: How many for a rule that runs statements. Fewer, because a rule with a loop
#: costs a thousand times as much to run as one expression, and because a
#: statement rule usually branches on its inputs, so five environments reach
#: more distinct paths than thirty do through straight-line arithmetic.
STATEMENT_TRIALS = 5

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


@dataclasses.dataclass
class Tally:
    """One kind of rule: how many agreed, how many did not, and why not."""

    agreed: int = 0
    differing: list[tuple[str, str]] = dataclasses.field(default_factory=list)
    unchecked: collections.Counter[str] = dataclasses.field(
        default_factory=collections.Counter
    )
    examples: dict[str, str] = dataclasses.field(default_factory=dict)

    def cannot(self, reason: str, key: str) -> None:
        self.unchecked[reason] += 1
        self.examples.setdefault(reason, key)

    @property
    def checked(self) -> int:
        return self.agreed + len(self.differing)


def _same(left: Any, right: Any) -> bool:
    """Whether two answers are the same number, allowing for float drift."""
    if isinstance(left, bool) != isinstance(right, bool):
        return False
    if isinstance(left, float) and isinstance(right, float):
        # `inf - inf` is nan, so a plain comparison would call two equal
        # infinities a difference. The game overflows a float in a handful of
        # rules and both sides overflow together.
        if left == right or (math.isnan(left) and math.isnan(right)):
            return True
        return abs(left - right) <= 1e-6 * max(1.0, abs(left), abs(right))
    return bool(left == right)


def run_statements(
    page: Any,
    bundle: Any,
    rng: random.Random,
    save: SaveState | None,
) -> tuple[str, str]:
    """Run both sides of a statement rule. Returns a verdict and its detail.

    The verdict is ``agreed``, ``differ``, or a reason it could not be run.

    **A read spelled differently on each side is not a disagreement**, and the
    statement check cannot spot that up front the way the expression check does:
    which slot ``save.Spelunk[9][r]`` is depends on how far a loop has got, so
    the reads cannot be listed before the rule is run. They are compared
    afterwards instead, from what each side had to draw a value for. Reported as
    its own reason, because it is this checker failing to line the two up rather
    than the page differing from the game.
    """
    for _trial in range(STATEMENT_TRIALS):
        draws = Draws(random.Random(rng.random()), save)
        here, there = Store(draws), Store(draws)
        try:
            left = run(page, here, Budget())
            right = run(bundle, there, Budget())
        except (Undecidable, RecursionError, OverflowError, TypeError) as problem:
            return f"run: {problem}", ""
        if here.asked != there.asked:
            only_page = sorted(here.asked - there.asked)[:3]
            only_bundle = sorted(there.asked - here.asked)[:3]
            return (
                "a read is spelled differently on each side",
                f"page only {only_page}, bundle only {only_bundle}",
            )
        if not _same(left, right):
            return "differ", f"{left!r} against {right!r}"
    return "agreed", ""


def _statement_rule(
    source: bytes,
    function: str,
    branch: Any,
    rendered: str,
    rng: random.Random,
    save: SaveState | None,
    names: Names,
    tally: Tally,
) -> None:
    key = f"{function}.{branch.key}"
    try:
        page = page_statements(rendered)
    except (Unsupported, RecursionError) as problem:
        tally.cannot(f"page: {problem}", key)
        return
    try:
        bundle = bundle_statements(branch.body, source, names)
    except (Unsupported, RecursionError) as problem:
        tally.cannot(f"bundle: {problem}", key)
        return
    verdict, detail = run_statements(page, bundle, rng, save)
    if verdict == "agreed":
        tally.agreed += 1
    elif verdict == "differ":
        tally.differing.append((key, detail))
    else:
        tally.cannot(verdict, key)


def _load_save(saves: Path, version: str) -> SaveState | None:
    """The newest real save, or nothing when the directory is not there.

    A missing save is not an error: this tool checked 668 rules before any save
    existed and still does. What changes is how many loops terminate, and the
    report says which run it was.
    """
    return newest_save(saves, Version(version)) if saves.is_dir() else None


def _expression_rule(
    key: str,
    expression: Node,
    rendered: str,
    source: bytes,
    names: Names,
    rng: random.Random,
    tally: Tally,
    unmatched: list[tuple[str, list[str], list[str]]],
) -> None:
    """Run one single-expression rule on both sides and record the outcome.

    The sibling of `_statement_rule`, for rules the page renders as one
    returned value rather than a body. Both sides are parsed independently --
    the page's rendered text and the bundle's own tree -- and then evaluated on
    the same drawn numbers.
    """
    try:
        bundle = convert(expression, source, names)
    except (Unsupported, RecursionError) as problem:
        tally.cannot(f"bundle: {problem}", key)
        return
    bare = _LABEL.sub(lambda one: one.group(1), rendered)
    try:
        page = parse(bare.removeprefix("return ").strip())
    except (Unsupported, RecursionError) as problem:
        tally.cannot(f"page: {problem}", key)
        return

    # A read spelled one way on the page and another in the bundle would draw
    # two different random numbers and look like a disagreement. That is this
    # checker failing to match them, not the page differing from the game, and
    # it is reported as such.
    here: set[str] = set()
    there: set[str] = set()
    leaves(page, here)
    leaves(bundle, there)
    if here != there:
        tally.unchecked["a read is spelled differently on each side"] += 1
        if "mismatch" not in tally.examples:
            tally.examples["mismatch"] = key
            unmatched.append((key, sorted(here - there), sorted(there - here)))
        return

    found = compare(page, bundle, rng)
    if found is None:
        tally.agreed += 1
    else:
        tally.differing.append((key, found))


def _arguments() -> argparse.Namespace:
    """What the run was asked for."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20b", help="Which build's sections.")
    parser.add_argument(
        "--saves",
        type=Path,
        default=paths.SAVES_ROOT,
        help="Real cloud saves, so a loop over a real list has a real bound.",
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Run every loop on drawn bounds, as before a save existed.",
    )
    return parser.parse_args()


def _rendered_as_one_value(rendered: str) -> bool:
    """Whether the page renders this rule as a single ``return`` of one value.

    A bundle branch that returns an expression may still be rendered as several
    lines on the page, and the two shapes are compared by different machinery,
    so a rule counts as an expression only where both sides agree it is one.
    """
    return rendered.startswith("return ") and "\n" not in rendered.strip()


def main() -> int:
    arguments = _arguments()

    source = load_bundle().data
    decipherer = Decipherer(arguments.version, source)
    save = None if arguments.no_save else _load_save(arguments.saves, arguments.version)
    names = Names(RENAME, engine_classes(decipherer.tree.root_node, source))
    rng = random.Random(20260829)
    expressions, statements = Tally(), Tally()
    unmatched: list[tuple[str, list[str], list[str]]] = []
    total = 0
    for function, _count in decipherer.names():
        for branch in decipherer.keys(function):
            total += 1
            expression = _returned(branch.body)
            rendered = decipherer.decipher(function, branch.key).formula
            if expression is None or not _rendered_as_one_value(rendered):
                _statement_rule(
                    source, function, branch, rendered, rng, save, names, statements
                )
                continue
            _expression_rule(
                f"{function}.{branch.key}",
                expression,
                rendered,
                source,
                names,
                rng,
                expressions,
                unmatched,
            )

    checked = expressions.checked + statements.checked
    print(f"{total} rules; {checked} run on both sides, "
          f"{expressions.agreed + statements.agreed} agreed every time")
    print("  real save used for list bounds: " + ("yes" if save else "no"))
    _report("one returned expression", expressions, TRIALS, unmatched)
    _report("statements", statements, STATEMENT_TRIALS, [])
    return 0


def _report(
    what: str,
    tally: Tally,
    trials: int,
    unmatched: list[tuple[str, list[str], list[str]]],
) -> None:
    print()
    print(f"  {what}: {tally.agreed} agreed over {trials} environments each, "
          f"{len(tally.differing)} disagreed, {sum(tally.unchecked.values())} "
          f"could not be run")
    for key, detail in tally.differing[:25]:
        print(f"           DISAGREED {key}: {detail}")
    for reason, count in tally.unchecked.most_common(14):
        where = f"  e.g. {tally.examples[reason]}" if reason in tally.examples else ""
        print(f"           {count:5}  {reason}{where}")
    for key, only_page, only_bundle in unmatched[:3]:
        print(f"  unmatched reads in {key}:")
        print(f"           page only:   {only_page[:6]}")
        print(f"           bundle only: {only_bundle[:6]}")


if __name__ == "__main__":
    raise SystemExit(main())
