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

from idleonwikibot.core.extract.code_literals import literal
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
    walk,
)
from idleonwikibot.facts.shapes.anchors import Literal, occurrences
from idleonwikibot.models.account.pets.companion_legacy_odds import CompanionLegacyOdds
from idleonwikibot.repos._core.places import Place

#: The array the companion screen pushes one weight per companion onto.
WEIGHTS_ON = b"this._GenINFO[137].push("

#: The dispatch key whose branch holds the five tier multipliers.
MULTIPLIERS_KEY = "COMP_foodtypeOdds"

#: How many food tiers Legacy has. Four is the other banner's count, and a
#: build that changed either has changed the pull.
TIERS = 5

#: The fewest companions a banner can hold. A stray push elsewhere would give a
#: short run, and a short run read as the weights would price the pool wrong.
LEAST = 5

#: How far past the dispatch key a multiplier may sit.
REACH = 900


def read_legacy_odds(root: Node, source: bytes) -> Record:
    """Legacy's per-companion weights and its five tier multipliers.

    Raises:
        FactNotFound: If either is not there in the shape described. **A
            partial answer is refused**: weights without multipliers price
            every tier the same, which is wrong without looking wrong.
    """
    weights = _weights(root, source)
    multipliers = _multipliers(root, source)
    return {"weights": weights, "multipliers": multipliers}


def _weights(root: Node, source: bytes) -> list[float]:
    """One weight per companion, in the pool's own order."""
    pushes = sorted(
        (call.start_byte, _only_number(call, source))
        for at in _found(source, WEIGHTS_ON, root)
        for call in _calls_at(root, at)
    )
    found = [value for _at, value in pushes if value is not None]
    if len(found) < LEAST:
        raise FactNotFound(
            f"the companion screen pushes {len(found)} weights, fewer than the "
            f"{LEAST} a banner holds"
        )
    return found


def _found(source: bytes, needle: bytes, within: Node) -> list[int]:
    """Every byte offset of ``needle`` inside ``within``."""
    offsets: list[int] = []
    at = source.find(needle, within.start_byte, within.end_byte)
    while at != -1:
        offsets.append(at)
        at = source.find(needle, at + 1, within.end_byte)
    return offsets


def _calls_at(root: Node, at: int) -> list[Node]:
    """Every call starting at byte ``at``: the push, and any call chained on it."""
    node = root.descendant_for_byte_range(at, at + 1)
    calls: list[Node] = []
    while node is not None and node.start_byte == at:
        if node.type == "call_expression":
            calls.append(node)
        node = node.parent
    return calls


def _only_number(node: Node, source: bytes) -> float | None:
    """The single number a ``push`` was given, or None for anything else."""
    numbers = sorted(
        (one for one in walk(node) if one.type == "number"),
        key=lambda one: one.start_byte,
    )
    # The subscript's own index is a number too, and it comes first in the
    # source: the weight is the last number, never the first (137, the
    # array's index, looks like data).
    if len(numbers) < 2:
        return None
    try:
        value = literal(numbers[-1], source)
    except FactNotFound:
        return None
    return float(value) if isinstance(value, int | float) and not isinstance(value, bool) else None


def _multipliers(root: Node, source: bytes) -> list[float]:
    """The tier multipliers, worst food first.

    The branch writes them **best first**, as a chain testing the highest tier
    before the lower ones, so they are reversed into the order every other tier
    list here is written in.
    """
    marks = occurrences(root, source, Literal(MULTIPLIERS_KEY))
    if not marks:
        raise FactNotFound(f"{MULTIPLIERS_KEY!r} is not in this build")
    at = marks[0].start_byte
    found: list[float] = []
    for node in _strings_after(root, source, at):
        text = source[node.start_byte : node.end_byte].decode("utf-8", "replace")
        try:
            found.append(float(text.strip("\"'")))
        except ValueError:
            continue
        if len(found) == TIERS:
            break
    if len(found) != TIERS:
        raise FactNotFound(
            f"the branch after {MULTIPLIERS_KEY!r} holds {len(found)} multipliers, "
            f"not the {TIERS} Legacy's food tiers need"
        )
    found.reverse()
    if found != sorted(found):
        raise FactNotFound(f"the tier multipliers do not rise: {found}")
    return found


def _strings_after(root: Node, source: bytes, at: int) -> list[Node]:
    """The string literals starting within ``REACH`` bytes after ``at``, in order."""
    strings: list[Node] = []
    for offset in range(at + 1, min(at + REACH + 1, root.end_byte)):
        if source[offset] not in b"\"'":
            continue
        node = root.descendant_for_byte_range(offset, offset + 1)
        while node is not None and node.start_byte == offset and node.type != "string":
            node = node.parent
        if node is not None and node.type == "string" and node.start_byte == offset:
            strings.append(node)
    return strings


COMPANION_LEGACY_ODDS = Fact(
    name="companion_legacy_odds",
    at=WHOLE_FILE,
    about="Legacy's per-companion weights and its five food-tier multipliers",
    read=read_legacy_odds,
    gives=CompanionLegacyOdds,
    publish=OneRow("legacy", place=Place("Pets")),
)
