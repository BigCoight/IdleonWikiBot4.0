"""The tome's unlock levels are a formula copied out of the game.

`subjects.tome.tome_level` is `Summoning.TomeLvReq` written in Python. A build that
moves one of its breakpoints would leave the copy quietly wrong -- every level
after the moved point, on a table of 121 -- so the copy is checked against the
formula the extractor reads out of the bundle rather than trusted.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from idleonwikibot.core.store.labels import OLD_SERIES, parse
from idleonwikibot.subjects.account.tome.tome import tome_level

#: Where `logic --markdown` leaves the rewritten rules.
RULES = Path("generated/exported")

#: The game's own name for the rule.
RULE = "Summoning.TomeLvReq"


def _formula() -> str:
    """The bundle's own TomeLvReq, or a skip when nothing has been extracted."""
    # The new series only. `O2.41` and `2021-04-02` sort after `1.22` by name and
    # are years older; a sweep leaves both in `generated/`.
    found = sorted(
        path
        for path in RULES.glob("*/logic/_rules.json")
        if (label := parse(path.parent.parent.name)) is not None
        and not label[0].startswith(OLD_SERIES)
        and "-" not in label[0]
    )
    if not found:
        pytest.skip("no extracted logic; run `logic --markdown` first")
    for path in reversed(found):
        rules = json.loads(path.read_text(encoding="utf-8"))
        rule = rules.get(RULE)
        if rule:
            return str(rule["formula"])
    pytest.skip(f"{RULE} is not in the extracted logic")


def test_the_unlock_level_matches_the_formula_the_game_ships() -> None:
    """Our copy agrees with the bundle's, across more lines than the game has."""
    formula = _formula()
    body = formula.removeprefix("return ").strip()
    theirs = eval(  # noqa: S307 - a rewritten formula in one variable
        body, {"__builtins__": {}, "max": max}, {"t": 0}
    )
    assert theirs == tome_level(0)

    for position in range(0, 200):
        theirs = eval(  # noqa: S307
            body, {"__builtins__": {}, "max": max}, {"t": position}
        )
        assert theirs == tome_level(position), (
            f"position {position}: the bundle says {theirs}, "
            f"tome.tome_level says {tome_level(position)}"
        )


def test_the_formula_still_has_the_breakpoints_the_copy_assumes() -> None:
    """The copy hard-codes 35, 60, 80 and 100; the bundle should still say so."""
    formula = _formula()
    breaks = [int(one) for one in re.findall(r"max\(0,\s*t\s*-\s*(\d+)\)", formula)]
    assert breaks == [35, 60, 80, 100], (
        f"TomeLvReq now breaks at {breaks}; tome.tome_level assumes "
        f"[35, 60, 80, 100] and has to be updated with it"
    )
