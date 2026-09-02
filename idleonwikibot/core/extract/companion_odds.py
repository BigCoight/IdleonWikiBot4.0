"""The companion pull's odds, read off the syntax tree.

The game keeps these nowhere a reader can find them. They are not in a shipped
table -- **neither as fractions nor as the percentages the wiki prints**, which
was checked both ways -- and they are not a named branch of a logic function
either. They are number literals inside
``_customBlock_RunCodeOfTypeXforThingY``, in a branch that dispatches on
``999 == e`` and then on a numeric food tier, which is why
:mod:`core.logic.dispatch` does not see it: that reader recognises string keys
like ``if ("BuyPrice" == e)`` and a numeric key is invisible to it.

**A pull walks these and stops at the first it is under.** Each row is one food
tier, worst first, and holds the cumulative chance of stopping in each of the
first four rarity bands; the fifth band is what is left. The band is then picked
uniformly, so one companion's chance is its band's share divided by how many
companions share that band.

**Read here rather than typed into an override.** They were typed once, by eye,
off the minified source, and two of the sixteen were wrong -- which reproduced
the wiki's table for three bands out of five and looked like a modelling problem
rather than a transcription error. Nothing in the file said so, and nothing
could have.
"""

from __future__ import annotations

from tree_sitter import Node, Tree

#: The dispatch function the odds live inside.
FUNCTION = b"_customBlock_RunCodeOfTypeXforThingY"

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


class OddsNotFound(ValueError):
    """The pull's odds are not where they have always been."""


def find_companion_odds(tree: Tree, source: bytes) -> list[list[float]]:
    """Every food tier's cumulative band thresholds, worst food first.

    Args:
        tree: The parsed bundle.
        source: That bundle's bytes.

    Returns:
        Four rows of four rising fractions.

    Raises:
        OddsNotFound: If the function, the calls or the numbers are not there
            in the shape described. **A partial answer is refused**: a tier
            short of a threshold reads as a band nobody can win, and a chance
            derived from it would be wrong without looking wrong.
    """
    function = _definition(tree, source)
    if function is None:
        raise OddsNotFound(f"{FUNCTION.decode()} is not in this build")
    calls = [
        node
        for node in _walk(function)
        if node.type == "call_expression"
        and source[node.start_byte : node.end_byte].startswith(PICKS_A_BAND)
    ]
    if not calls:
        raise OddsNotFound("the pull makes no call that picks a rarity band")

    first = min(one.start_byte for one in calls) - LOOKBACK
    last = max(one.end_byte for one in calls)
    found = sorted(
        (node.start_byte, value)
        for node in _walk(function)
        if node.type == "number" and first <= node.start_byte <= last
        for value in [_fraction(source[node.start_byte : node.end_byte])]
        if value is not None
    )
    values = [value for _at, value in found]
    if len(values) != PER_TIER * TIERS:
        raise OddsNotFound(
            f"the pull holds {len(values)} thresholds, not the "
            f"{PER_TIER * TIERS} that {TIERS} food tiers of {PER_TIER} need"
        )
    tiers = [values[at : at + PER_TIER] for at in range(0, len(values), PER_TIER)]
    for at, tier in enumerate(tiers):
        if tier != sorted(tier):
            raise OddsNotFound(f"food tier {at}'s thresholds do not rise: {tier}")
    return tiers


def _definition(tree: Tree, source: bytes) -> Node | None:
    """The function's own definition, which is the largest thing named for it.

    The name appears a dozen times -- every call site is an assignment holding
    it -- and all but one are a few dozen bytes. The definition is the twenty
    thousand.
    """
    found = [
        node
        for node in _walk(tree.root_node)
        if node.type == "assignment_expression"
        and FUNCTION in source[node.start_byte : node.start_byte + len(FUNCTION) + 12]
    ]
    return max(found, key=lambda one: one.end_byte - one.start_byte) if found else None


def _fraction(raw: bytes) -> float | None:
    """A literal that could be a probability, or None for anything else."""
    try:
        value = float(raw)
    except ValueError:
        return None
    return value if 0 < value < 1 else None


def _walk(node: Node) -> list[Node]:
    found: list[Node] = []
    stack = [node]
    while stack:
        one = stack.pop()
        found.append(one)
        stack.extend(one.children)
    return found
