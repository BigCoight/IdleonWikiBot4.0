"""Does a rule compute something a game value could be?

The other checks all compare two readings of the same code, and there is a whole
class of defect none of them can see: **a rule that reads the wrong slot is
faithful to the bundle and useless on the page.** Both sides compute the same
nonsense and agree about it perfectly.

So this asks a different question. Run each rule against a *real* cloud save and
look at the answer itself. ``nan``, ``inf``, a bonus that is negative, a number
with thirty digits -- none of that proves a rule wrong, and all of it finds
rules worth a person's attention that no comparison reaches.

**Only an answer nothing was invented for is judged.** A rule reading a value
this checker could not supply gets a random number, and random numbers produce
absurd answers on their own. Those are counted and never reported, which is what
keeps the list short enough to read.

**One account.** A rule that comes out 0 here may be content this player has
never reached, so a zero is never called absurd -- only a value that could not be
right for anybody is.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import math
import random
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.save.dating import taken_at
from idleonwikibot.core.save.state import load_save
from idleonwikibot.core.tools.checks.oracle import Game
from idleonwikibot.core.tools.checks.value_eval import Undecidable
from idleonwikibot.core.tools.checks.value_page import Unsupported
from idleonwikibot.repos._core.version import Version

#: Arguments to try a rule with. The game indexes its own tables with small
#: numbers, and a rule that is fine at 0 and 1 and nonsense at 2 is worth
#: hearing about; going further finds nothing new and costs a run each.
ARGUMENTS = (0.0, 1.0, 2.0)

#: Beyond this a number is not a game value under any reading. The game does
#: reach 1e30 in a few places -- damage, and the cost curves late in a world --
#: so the bar is set well above where it stops being suspicious.
ABSURD = 1e60


@dataclasses.dataclass(frozen=True, slots=True)
class Odd:
    """One rule, one set of arguments, and what came out."""

    rule: str
    arguments: tuple[float, ...]
    answer: Any
    why: str


def judge(answer: Any) -> str:
    """Why an answer could not be a game value, or ``""`` if it could be.

    A zero is never judged. This is one account, and a rule that reads a
    feature nobody here has reached answers 0 for a reason that says nothing
    about the rule.
    """
    if isinstance(answer, bool) or not isinstance(answer, (int, float)):
        return ""
    found = float(answer)
    if math.isnan(found):
        return "not a number"
    if math.isinf(found):
        return "infinite"
    if abs(found) > ABSURD:
        return f"a magnitude no game value takes ({found:.3g})"
    return ""


def sweep(game: Game, rng: random.Random) -> tuple[list[Odd], collections.Counter[str]]:
    """Every rule, on every small set of arguments, over one real save."""
    odd: list[Odd] = []
    counted: collections.Counter[str] = collections.Counter()
    for name, branch in sorted(game.branches()):
        function, _, key = name.partition(".")
        for arguments in _arguments(len(branch.params)):
            try:
                answer, invented, _from_save = game.answer(
                    function, key, arguments, rng
                )
            except (
                Undecidable,
                Unsupported,
                RecursionError,
                TypeError,
                OverflowError,
            ):
                counted["could not be run"] += 1
                continue
            if invented:
                counted["ran only by inventing a read"] += 1
                continue
            counted["judged"] += 1
            why = judge(answer)
            if why:
                odd.append(Odd(name, arguments, answer, why))
    return odd, counted


def _arguments(count: int) -> list[tuple[float, ...]]:
    """The argument sets to try a rule of this arity with.

    One value at a time rather than every combination: a rule of four
    parameters has 81 combinations and the extra 78 find nothing a person would
    read. Every parameter is varied, one run each, with the rest at zero.
    """
    if count == 0:
        return [()]
    found = [tuple(0.0 for _ in range(count))]
    for at in range(count):
        for value in ARGUMENTS[1:]:
            row = [0.0] * count
            row[at] = value
            found.append(tuple(row))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20b")
    parser.add_argument("--save", type=Path, default=paths.SAVES_ROOT / "latest.json")
    arguments = parser.parse_args()

    version = Version(arguments.version)
    save = load_save(arguments.save, version)
    game = Game(Decipherer(arguments.version, load_bundle().data), save, version)
    odd, counted = sweep(game, random.Random(20260829))

    print(f"save taken {taken_at(save.raw)}")
    for reason, count in counted.most_common():
        print(f"  {count:6}  runs {reason}")
    print()
    print(f"  {len(odd)} answers a game value could not be:")
    for one in odd[:60]:
        print(f"        {one.rule}{one.arguments}: {one.why}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
