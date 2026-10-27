"""Does a deciphered rule compute what the game's own function computes?

The question this project has never been able to ask. Every check before it
compares two readings of the bundle that both came from here -- the page against
the rewriter, the rewriter against the parser -- so a mistake shared by both is
invisible to all of them. This puts one reading on one side and **the game's own
compiled function** on the other, over the same real save.

    this project : core.tools.checks.oracle.Game -- these rules, this evaluator, the real save
    the game     : harness.run.ask               -- the game's own code, in Node, the same save

**A difference here is this project's.** Where neither side is this code, a
difference is about the environment. Here one side is this project's reading of
the bundle, so a difference is a defect in the corpus until something else
explains it.

Which is why the bar for comparing at all is high, and both sides have to clear
it:

- This project's side must have invented nothing. `Game.answer` counts the reads
  it could
  not supply, and an answer resting on a random number is not a reading of
  anything.
- The game's side must have invented nothing, thrown nothing, and read no cache
  the game fills during its load sequence. `harness.run.Answer.usable` is that.

Everything that fails the bar is counted and named. An unchecked rule is the
thing this is least entitled to be quiet about.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import random
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.harness import environment, run
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.save.dating import taken_at
from idleonwikibot.core.save.evidence import newest_save
from idleonwikibot.core.tools.checks.absurdity import _arguments
from idleonwikibot.core.tools.checks.oracle import Game, compare
from idleonwikibot.core.tools.checks.value_eval import Undecidable
from idleonwikibot.core.tools.checks.value_page import Unsupported
from idleonwikibot.repos._core.version import Version

#: Why a rule could not be compared, in the order a reader should meet them.
ORDER = (
    "the game has no function of that name",
    "the game's own code threw",
    "the game read a cache it fills at load",
    "the game needed a read nothing can supply",
    "our evaluator could not run it",
    "our answer needed an invented read",
    "differ",
    "agree",
)


@dataclasses.dataclass
class Report:
    """How the deciphered rules stand against the game's own functions."""

    counted: collections.Counter[str] = dataclasses.field(
        default_factory=collections.Counter
    )
    #: rule, arguments, the game's answer, this project's.
    differing: list[tuple[str, tuple[Any, ...], Any, Any]] = dataclasses.field(
        default_factory=list
    )
    #: How many distinct rules were compared at least once.
    rules_compared: set[str] = dataclasses.field(default_factory=set)


def _questions(game: Game) -> list[tuple[str, str, tuple[Any, ...]]]:
    """Every rule in the corpus, on a few small argument sets.

    The same spread the absurdity sweep uses, and for the same reason: the game
    indexes its own tables with small numbers, and a rule that is right at 0 and
    wrong at 2 is worth hearing about. Every combination of three values over
    four parameters is 81 runs and finds nothing the first few do not.
    """
    found: list[tuple[str, str, tuple[Any, ...]]] = []
    for name, branch in sorted(game.branches()):
        function, _, key = name.partition(".")
        for arguments in _arguments(len(branch.params)):
            found.append((function, key, arguments))
    return found


def check(game: Game, source: bytes, world: environment.Environment) -> Report:
    """Ask both sides everything, and account for every answer."""
    report = Report()
    questions = _questions(game)
    calls = [
        run.Call(
            name=f"{function}.{key}#{at}",
            function=function,
            arguments=(key, *arguments),
        )
        for at, (function, key, arguments) in enumerate(questions)
    ]
    # Cold on both sides. The harness can warm its caches by running every
    # call twice, and this evaluator cannot -- it answers a cache read with 0,
    # which is what the game does cold. Warming one side and not the other makes
    # `FishingToolkit.POW` differ 10 against 0 with nothing wrong in either.
    theirs = run.ask(source, world, calls, warm_up=False).by_name()
    rng = random.Random(20260829)

    for at, (function, key, arguments) in enumerate(questions):
        rule = f"{function}.{key}"
        answer = theirs.get(f"{rule}#{at}")
        if answer is None or answer.missing:
            report.counted["the game has no function of that name"] += 1
            continue
        if answer.threw:
            report.counted["the game's own code threw"] += 1
            continue
        if answer.cold_cache:
            report.counted["the game read a cache it fills at load"] += 1
            continue
        if answer.invented:
            report.counted["the game needed a read nothing can supply"] += 1
            continue
        try:
            ours, invented, _read = game.answer(function, key, arguments, rng)
        except (Undecidable, Unsupported, RecursionError, TypeError, OverflowError):
            report.counted["our evaluator could not run it"] += 1
            continue
        if invented:
            report.counted["our answer needed an invented read"] += 1
            continue
        report.rules_compared.add(rule)
        if compare(answer.value, ours):
            report.counted["agree"] += 1
        else:
            report.counted["differ"] += 1
            report.differing.append((rule, arguments, answer.value, ours))
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20b", help="Which build's tables.")
    parser.add_argument("--saves", type=Path, default=paths.SAVES_ROOT)
    arguments = parser.parse_args()

    version = Version(arguments.version)
    save = newest_save(arguments.saves, version)
    if save is None:
        raise SystemExit(f"No saves in {arguments.saves}")
    source = load_bundle().data
    game = Game(Decipherer(arguments.version, source), save, version)
    world = environment.build(save, version)

    print(f"save taken {taken_at(save.raw)}; {len(game.branches())} deciphered rules")
    try:
        report = check(game, source, world)
    except run.NoRuntime as problem:
        raise SystemExit(str(problem)) from problem

    total = sum(report.counted.values())
    print(f"{total} questions put to both sides")
    print(f"{len(report.rules_compared)} distinct rules compared at least once")
    print()
    for reason in ORDER:
        count = report.counted.get(reason, 0)
        if count:
            print(f"  {count:6}  {reason}")
    print()
    print("  our rule and the game's own function disagree:")
    for rule, given, theirs, ours in report.differing[:40]:
        print(f"        {rule}{given}: the game {theirs!r}, we {ours!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
