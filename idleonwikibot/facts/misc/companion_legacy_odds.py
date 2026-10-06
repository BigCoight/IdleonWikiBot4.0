"""Legacy's own pull odds, which are a second system rather than a second table.

The game runs **two** companion banners and prices them differently. The one
`facts.misc.companion_odds` reads walks four food tiers of cumulative band
thresholds. Legacy walks **five** tiers of multipliers over a per-companion
weight, and the two share no numbers at all.

**The weights are reciprocals, which is why they hide.** The game stores
``350`` and the screen divides -- ``100 / 350`` is King Doot's 0.28% -- so the
percentages the wiki prints appear nowhere in the bundle in any spelling. A
search for them finds nothing and means nothing; the number to look for is
``6.62``.

**The weights are on an actor, not in a `_customBlock_`.** They are pushed onto
the companion screen's own `_GenINFO[137]`, which is why this fact reads the
whole file rather than one dispatch function.

**Which banner is up is a saved option.** `_customBlock_PetSetInfo(999, n)`
reads pool 2 when ``OptionsListAccount[351]`` is nought and pool 0 otherwise,
so the game offers Shallow Waters or Legacy and never pool 1 -- Fallen Spirits
can be seen in the Pet Park and not bought. `COMP_foodCost` and
`COMP_foodtypeOdds` branch on the same option, five tiers against four.

**A band is capped, not scaled past the end.** Each band's scaled share is
taken in order and clipped by what is left, so the commons reach nought at the
fifth tier -- the wiki's "Tier 5 removes Legacy Common Companions" is that
arithmetic rather than a rule of its own. Weights, multipliers and that clip
reproduce **55 of 55** of the wiki's figures, eleven companions across five
tiers.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
    walk,
)
from idleonwikibot.models.misc.companion_legacy_odds import CompanionLegacyOdds

#: The array the companion screen pushes one weight per companion onto.
WEIGHTS_ON = b"this._GenINFO[137].push("

#: The dispatch key whose branch holds the five tier multipliers.
MULTIPLIERS_KEY = '"COMP_foodtypeOdds"'

#: How many food tiers Legacy has. Four is the other banner's count, and a
#: build that changed either has changed the pull.
TIERS = 5

#: The fewest companions a banner can hold. A stray push elsewhere would give a
#: short run, and a short run read as the weights would price the pool wrong.
LEAST = 5

#: How far past the dispatch key a multiplier may sit.
REACH = 900


def read_legacy_odds(body: Node, source: bytes) -> Record:
    """Legacy's per-companion weights and its five tier multipliers.

    Raises:
        FactNotFound: If either is not there in the shape described. **A
            partial answer is refused**: weights without multipliers price
            every tier the same, which is wrong without looking wrong.
    """
    weights = _weights(body, source)
    multipliers = _multipliers(body, source)
    return {"weights": weights, "multipliers": multipliers}


def _weights(body: Node, source: bytes) -> list[float]:
    """One weight per companion, in the pool's own order."""
    pushes = sorted(
        (node.start_byte, _only_number(node, source))
        for node in walk(body)
        if node.type == "call_expression"
        and source[node.start_byte : node.end_byte].startswith(WEIGHTS_ON)
    )
    found = [value for _at, value in pushes if value is not None]
    if len(found) < LEAST:
        raise FactNotFound(
            f"the companion screen pushes {len(found)} weights, fewer than the "
            f"{LEAST} a banner holds"
        )
    return found


def _only_number(node: Node, source: bytes) -> float | None:
    """The single number a ``push`` was given, or None for anything else."""
    numbers = sorted(
        (one for one in walk(node) if one.type == "number"),
        key=lambda one: one.start_byte,
    )
    # **The subscript's own index is a number too**, and it comes first in the
    # source. `walk` returns no particular order, so they are sorted rather
    # than trusted -- reading the wrong one gave every companion the weight
    # 137, which is the array's index and looks like data.
    if len(numbers) < 2:
        return None
    raw = source[numbers[-1].start_byte : numbers[-1].end_byte]
    try:
        return float(raw)
    except ValueError:
        return None


def _multipliers(body: Node, source: bytes) -> list[float]:
    """The tier multipliers, worst food first.

    The branch writes them **best first**, as a chain testing the highest tier
    before the lower ones, so they are reversed into the order every other tier
    list here is written in.
    """
    marks = [
        node.start_byte
        for node in walk(body)
        if node.type == "string"
        and source[node.start_byte : node.end_byte].decode("utf-8", "replace")
        == MULTIPLIERS_KEY
    ]
    if not marks:
        raise FactNotFound(f"{MULTIPLIERS_KEY} is not in this build")
    at = min(marks)
    found: list[float] = []
    for node in sorted(walk(body), key=lambda one: one.start_byte):
        if node.type != "string" or not at < node.start_byte <= at + REACH:
            continue
        text = source[node.start_byte : node.end_byte].decode("utf-8", "replace")
        try:
            found.append(float(text.strip("\"'")))
        except ValueError:
            continue
        if len(found) == TIERS:
            break
    if len(found) != TIERS:
        raise FactNotFound(
            f"the branch after {MULTIPLIERS_KEY} holds {len(found)} multipliers, "
            f"not the {TIERS} Legacy's food tiers need"
        )
    found.reverse()
    if found != sorted(found):
        raise FactNotFound(f"the tier multipliers do not rise: {found}")
    return found


COMPANION_LEGACY_ODDS = Fact(
    name="companion_legacy_odds",
    at=WHOLE_FILE,
    about="Legacy's per-companion weights and its five food-tier multipliers",
    read=read_legacy_odds,
    gives=CompanionLegacyOdds,
    publish=OneRow("legacy", category="Misc"),
)
