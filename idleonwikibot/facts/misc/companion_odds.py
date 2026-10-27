"""The companion pull's odds, read off the syntax tree.

The game keeps these nowhere a reader can find them. They are not in a shipped
table -- **neither as fractions nor as the percentages the wiki prints**, which
was checked both ways -- and they are not a named branch of a logic function
either. They are number literals inside
``_customBlock_RunCodeOfTypeXforThingY``, in a branch that dispatches on
``999 == e`` and then on a numeric food tier, which is why
:mod:`core.logic.dispatch` does not see it: that reader recognises string keys
like ``if ("BuyPrice" == e)``, and a numeric key is invisible to it.

**A pull walks these and stops at the first it is under.** Each row is one food
tier, worst first, and holds the cumulative chance of stopping in each of the
first four rarity bands; the fifth band is whatever is left. The band is then
picked uniformly, so one companion's chance is its band's share divided by how
many companions share that band.

**Read here rather than typed into an override.** They were typed once, by eye,
off the minified source, and two of the sixteen were wrong -- which reproduced
the wiki's table for three bands out of five and read as a modelling problem
rather than a transcription error. Nothing in the file said so, and nothing
could have.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record, walk
from idleonwikibot.models._core.base import Model

#: The dispatch function the odds live inside.
BLOCK = "RunCodeOfTypeXforThingY"

#: The call that marks the region choosing a rarity band. Every branch of the
#: pull reads its band edges through this, so the calls bound the numbers.
PICKS_A_BAND = b"m._customBlock_PetSetInfo(999"

#: How far before the first such call a tier's first threshold may sit. The
#: comparison precedes the call it guards, and the widest gap seen is under two
#: hundred characters; the slack is for a build that spells it differently.
LOOKBACK = 400

#: How many thresholds one food tier has, and how many tiers there are. Both
#: are checked rather than assumed: a build that changes either has changed the
#: pull, and a silently shorter answer would be read as the odds.
PER_TIER = 4
TIERS = 4


def read_odds(body: Node, source: bytes) -> Record:
    """Every food tier's cumulative band thresholds, worst food first.

    Raises:
        FactNotFound: If the calls or the numbers are not there in the shape
            described. **A partial answer is refused**: a tier short of a
            threshold reads as a band nobody can win, and a chance derived from
            it would be wrong without looking wrong.
    """
    calls = [
        node
        for node in walk(body)
        if node.type == "call_expression"
        and source[node.start_byte : node.end_byte].startswith(PICKS_A_BAND)
    ]
    if not calls:
        raise FactNotFound("the pull makes no call that picks a rarity band")

    first = min(one.start_byte for one in calls) - LOOKBACK
    last = max(one.end_byte for one in calls)
    found = sorted(
        (node.start_byte, value)
        for node in walk(body)
        if node.type == "number" and first <= node.start_byte <= last
        for value in [_fraction(node, source)]
        if value is not None
    )
    values = [value for _at, value in found]
    if len(values) != PER_TIER * TIERS:
        raise FactNotFound(
            f"the pull holds {len(values)} thresholds, not the "
            f"{PER_TIER * TIERS} that {TIERS} food tiers of {PER_TIER} need"
        )
    tiers = [values[at : at + PER_TIER] for at in range(0, len(values), PER_TIER)]
    for at, tier in enumerate(tiers):
        if tier != sorted(tier):
            raise FactNotFound(f"food tier {at}'s thresholds do not rise: {tier}")
    return {"tiers": [{"tier": at, "thresholds": one} for at, one in enumerate(tiers)]}


def _fraction(node: Node, source: bytes) -> float | None:
    """A literal that could be a probability, or None for anything else."""
    try:
        value = literal(node, source)
    except FactNotFound:
        return None
    if not isinstance(value, int | float) or isinstance(value, bool):
        return None
    return float(value) if 0 < value < 1 else None


class Tier(Model):
    """One of ``CompanionOddsRecord.tiers``."""

    tier: int
    thresholds: list[float]


class CompanionOddsRecord(Model):
    """The ``companion_odds`` record."""

    tiers: list[Tier]


COMPANION_ODDS = Fact(
    name="companion_odds",
    at=Block(BLOCK),
    about="the companion pull's cumulative band thresholds, per food tier",
    read=read_odds,
    gives=CompanionOddsRecord,
)
