"""The max levels the game raises past their default, and what raises each.

Each is a branch of a block written as one rounded sum, ``Math.round(<base> +
[<times> *] <Block>("<key>", n, 0) + ...)``: the base, then every source with
the number it is multiplied by (``times``, 1 where the code writes none). A
source's name, its system and what it adds are the bonus flow's
(`StatBonusRepo`, :mod:`core.wiki.max_levels`); this reads only the sum.

- ``Divinity.BlessingMaxLV``: every god's blessing.
- ``FarmingStuffs.LandRank5thColumnMaxLV``: the fifth column of land rank upgrades.
- ``GamingStatType.MaxSnailLV``: the Immortal Snail.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.facts.shapes.holes import Called, Int, Terms
from idleonwikibot.facts.shapes.join import InBranch, Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.misc.max_level_rules import MaxLevelRules

#: A source: a block called with a key and a number, multiplied or not, or rounded up.
SUM = Terms(kinds=(
    ("$call * $times", {"call": Called(), "times": Int(1, 9999)}),
    ("$times * $call", {"call": Called(), "times": Int(1, 9999)}),
    ("ceil($call)", {"call": Called()}),
    ("$call", {"call": Called()}),
))

#: Each rule, by ``Block.Key`` as the bonus flow names it.
RULES = {
    "Divinity.BlessingMaxLV": ("Divinity", "BlessingMaxLV"),
    "FarmingStuffs.LandRank5thColumnMaxLV": ("FarmingStuffs", "LandRank5thColumnMaxLV"),
    "GamingStatType.MaxSnailLV": ("GamingStatType", "MaxSnailLV"),
}


def _record(parts: dict[str, Any]) -> Record:
    """``{"rules": {rule: {"base": n, "sources": [{block, bonus, number, times}]}}}``.

    Raises:
        FactNotFound: If a rule has no base or no source.
    """
    rules = {}
    for rule, read in parts.items():
        held = read["sum"]
        if held["base"] is None or not held["terms"]:
            raise FactNotFound(f"{rule} is not a base and sources")
        rules[rule] = {
            "base": int(held["base"]),
            "sources": [{**one["call"], "times": one.get("times", 1)} for one in held["terms"]],
        }
    return {"rules": rules}


MAX_LEVEL_RULES = Fact(
    name="max_level_rules",
    at=WHOLE_FILE,
    about="the max levels the game raises past their default, and what raises each",
    read=Join({
        rule: InBranch(block, key, Pieces(("round($sum)",), holes={"sum": SUM}))
        for rule, (block, key) in RULES.items()
    }, record=_record),
    gives=MaxLevelRules,
    publish=OneRow("max_level_rules", category="Misc"),
)
