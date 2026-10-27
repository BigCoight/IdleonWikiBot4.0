"""Every resolved span of save slots, and whether the group can be named.

A loop walking ``save.TowerInfo[9]`` through ``[17]`` is written on the loop's
header as ``save.TowerInfo[9..17]``, and the group is a thing in its own right:
nine slots that are one feature. **A span's name and its members' names are not
the same claim.** Calling the range "Tower upgrade levels" says nothing about
what slot 11 holds, and naming slot 11 says nothing about the range.

Four routes reach a span, and **only the person names one.**

**Written down.** An entry in ``overrides/names/save_indexes/`` spelled
``span = [20, 99]`` names the group directly, with its evidence. That is the
route that matters, because of *why* the derived ones cannot name: every other
naming route in this package keys on a slot being read **individually**
somewhere the game attaches a word to it, and a span is by definition read only
in bulk inside a loop. Measured across the corpus, in every container that has a
span the named indices sit outside it -- Divinity names 24, 25, 26, 27 and 39
against a span of 12..23; FarmUpg names 1 and 19 against a span starting at 20.
This is a structural blind spot rather than an oversight, and no amount of
re-running the other routes fills it.

**Derived from the members.** Where every slot in the range carries a name and
those names share a word, the shared word is what the group is. Anything less is
``unreachable``.

**Walked.** That the bundle's own loops walk the run, which says which slots
move together and not what they are.

**Compared.** That the game measures the run's slots against a block it named --
``save.TowerInfo[66 + i]`` against ``WorkbenchStuff("TowerBuildReq", i, 0)``.

**A block.** That the run is one piece of a partition the container's own loops
cut, and where the pieces tile it to exactly a real save's length, that a save
agrees about the shape.

The last three carry ``names_alone = False`` and no name at all, so a run
reached by all three and written down by nobody is still ``unreachable`` -- with
three routes' evidence sitting on the row. Measured on 1.20d, that is the
outcome for every one of the 204 runs the bundle walks bar the seven a person
has written down, and it is the answer rather than a shortfall: what the game
does with a run of slots is not a word for it.

A written-down entry is not re-judged against the derived route. It is a
person's answer with evidence attached, and a second opinion computed beside it
could only agree pointlessly or contradict the file that is meant to settle it.

**Two places state a range, and they see different things.** `logic.spans` writes
one onto a loop header while rewriting a rule, so the corpus states every range a
*deciphered rule* walks -- 7 of them, because a rule's loop bound is usually the
caller's argument rather than a number. The bundle states far more: a `for` whose
ends are both literals fixes its variable, and 204 runs fall out of that on 1.20d
against the corpus's 7. Both are kept and neither is preferred: a run two rules
render is a run readers meet, and a run only the bundle walks is one they will
meet as soon as that code is deciphered.

A derived run carries **no name**. It says which slots move together and nothing
about what they are, which is the same shape the write inference has: reaching
the thing is what the route is worth.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping, Sequence

from idleonwikibot.core.extract.blocks import Partition
from idleonwikibot.core.extract.compared import Comparison
from idleonwikibot.core.naming.verdicts import (
    Route,
    Row,
    Strength,
    Verdict,
    judge,
    words,
)
from idleonwikibot.repos._core.overrides import SaveIndex, save_indexes, save_spans

SUBJECT = "slot span"

#: ``save.TowerInfo[9..17]`` as the loop header writes it, with or without a
#: name already annotated into it. The trailing group is what makes this
#: survive its own output: once a span is named the header reads
#: ``save.FarmUpg[20..99 = Exotic Market levels]``, and a pattern that
#: insisted on `]` after the digits would stop finding exactly the spans
#: that had been answered.
_SPAN = re.compile(r"\bsave\.(\w+)\[(\d+)\.\.(\d+)(?:[ =?][^\]]*)?\]")

#: How wide a span may be before its members are not worth asking about. A loop
#: over four hundred slots is a container, not a feature, and the shared word its
#: members would produce says only what the container is called.
WIDEST = 64


def _rendered(formulas: Iterable[str]) -> dict[tuple[str, int, int], int]:
    """Every span the corpus renders, and how many rules render it.

    Counted once per formula: a rule reading the same span twice asks the same
    question twice, and weighting it double would rank it above a span two
    rules genuinely share.
    """
    seen: dict[tuple[str, int, int], int] = {}
    for formula in formulas:
        for span in {
            (m.group(1), int(m.group(2)), int(m.group(3)))
            for m in _SPAN.finditer(formula)
        }:
            seen[span] = seen.get(span, 0) + 1
    return seen


def _member_routes(
    members: list[SaveIndex | None], low: int, high: int
) -> tuple[list[Route], list[str]]:
    """What the named slots inside one span say about the span as a whole.

    The group is only named where **every** slot in it is named and the names
    share a word. A partly-named range says nothing true of the whole, and a
    range wider than `WIDEST` is a container rather than a feature, so its
    shared word would name the container and not the group.
    """
    named = [entry for entry in members if entry is not None]
    if not named:
        return [], ["members"]
    if len(named) < len(members):
        return [
            Route(
                origin="members",
                strength=Strength.WEAK,
                name=None,
                evidence=f"{len(named)} of {len(members)} slots in the range "
                "carry a name, so nothing is true of the whole group",
            )
        ], ["members"]
    if high - low + 1 > WIDEST:
        return [], ["members"]
    shared = set.intersection(*(words(entry.name) for entry in named))
    if not shared:
        return [
            Route(
                origin="members",
                strength=Strength.WEAK,
                name=None,
                evidence=f"all {len(named)} slots are named and the names "
                "share no word, so the group is not one thing",
            )
        ], ["members"]
    return [
        Route(
            origin="members",
            strength=Strength.WEAK,
            name=" ".join(sorted(shared)),
            evidence=f"every slot from {low} to {high} is named, and "
            f"all {len(named)} names share {sorted(shared)}",
        )
    ], []


def _walked_route(sites: int, low: int, high: int) -> Route:
    """That the bundle's own loops walk this run, which names nothing.

    Strong, because it is arithmetic over the source rather than an inference,
    and nameless, because a run of slots moving together says they are one
    feature and not which feature. A route that answered "TowerInfo" here would
    be naming the run after the container it is in.
    """
    return Route(
        origin="walked",
        strength=Strength.STRONG,
        name=None,
        evidence=f"{sites} of the bundle's loops walk slots {low} to {high} "
        "together, with both ends fixed by literals",
        names_alone=False,
    )


def _compared_route(against: Sequence[Comparison]) -> Route:
    """That the game measures this run's slots against a block it named.

    ``save.TowerInfo[66 + i]`` against ``WorkbenchStuff("TowerBuildReq", i, 0)``
    says slot ``66 + i`` is on the same scale as the *i*-th tower's build
    requirement. Strong, because the correspondence is arithmetic rather than
    inference, and **nameless**, because what the run is measured against is not
    what the run is called: the progress towards a requirement and the
    requirement itself are both measured against ``TowerBuildReq``.
    """
    quoted = ", ".join(f"`{one.spelled}`" for one in against[:3])
    more = f" and {len(against) - 3} more" if len(against) > 3 else ""
    sites = sum(len(one.sites) for one in against)
    return Route(
        origin="compared",
        strength=Strength.STRONG,
        name=None,
        evidence=f"the game measures these slots against {quoted}{more} at the "
        f"same index, in one expression, {sites} times",
        names_alone=False,
    )


def _block_route(found: Partition, low: int, high: int) -> Route:
    """That this run is one block of a container its loops cut up.

    What it claims is the boundary and nothing else: that the container's own
    loops start something here and stop it at ``high``. Where the blocks tile
    the container to exactly a real save's length that is corroboration from
    outside the bundle, and it is said as a length rather than as a meaning.
    """
    place = found.blocks.index((low, high)) + 1
    shape = (
        f"the container's {found.runs} runs cut it into {len(found.blocks)} "
        f"blocks, {found.shape}, and this is the {_ordinal(place)}"
    )
    if found.matches_a_save:
        shape += f"; a real save holds exactly {found.held} entries in it"
    elif found.held is not None:
        shape += f"; a real save holds {found.held}, against {found.top + 1} walked"
    return Route(
        origin="block",
        strength=Strength.STRONG,
        name=None,
        evidence=shape,
        names_alone=False,
    )


#: Enough ordinals for the widest partition measured. `MonsterAlive` has 31
#: blocks on 1.20d and nothing has more; past the list the number is spelled,
#: which reads worse and is never wrong.
_ORDINALS = ("first", "second", "third", "fourth", "fifth")


def _ordinal(place: int) -> str:
    return _ORDINALS[place - 1] if place <= len(_ORDINALS) else f"block {place}"


def collect(
    formulas: Iterable[str],
    walked: dict[tuple[str, int, int], int] | None = None,
    compared: Mapping[str, Sequence[Comparison]] | None = None,
    partition: Mapping[str, Partition] | None = None,
) -> list[Row]:
    """Every span the corpus renders or the bundle walks, judged.

    Args:
        formulas: The deciphered rules' text.
        walked: Runs the bundle's own loops walk, and how many sites walk each,
            from `extract.indexes`. Optional, so a caller with only a corpus
            still gets the rendered ones.
        compared: Per container, the calls its slots are measured against, from
            `extract.compared`. A comparison reaches a run when its offset is
            the run's first slot: that is what makes it a fact about this run
            rather than about somewhere else in the container.
        partition: Per container, how its runs cut it up, from
            `extract.blocks`.

    Returns:
        One row per span. **Not one of the routes here carries a name**, so a
        run nobody has written down comes back `unreachable` however much
        evidence reached it, and the evidence is on the row. That is the honest
        answer rather than a shortfall: a run of slots the game only ever reads
        in bulk has nothing in the bundle attaching a word to it.
    """
    seen = _rendered(formulas)
    by_loop = walked or {}
    against = compared or {}
    cut = partition or {}
    recorded = save_indexes()
    written_down = save_spans()
    rows: list[Row] = []
    for container, low, high in sorted(set(seen) | set(by_loop)):
        members = [
            recorded.get((container, (index,))) for index in range(low, high + 1)
        ]
        named = sum(1 for entry in members if entry is not None)
        sites = by_loop.get((container, low, high), 0)
        note = f"{high - low + 1} slots, {named} of them named"
        if sites:
            note += f", walked by {sites} of the bundle's loops"
        entry = written_down.get((container, low, high))
        if entry is not None:
            # Somebody has written this span down, so the derived routes are not
            # consulted at all. They exist to reach a span nobody has named; a
            # recorded entry is a person's answer with its evidence attached,
            # and re-deriving beside it would either agree pointlessly or
            # disagree with the file that is meant to be authoritative.
            rows.append(_recorded_row(entry, seen.get((container, low, high), 0), note))
            continue
        routes, tried = _member_routes(members, low, high)
        if sites:
            routes = [*routes, _walked_route(sites, low, high)]
        else:
            tried = [*tried, "walked"]
        anchored = [
            one for one in against.get(container, ()) if one.offset == low
        ]
        if anchored:
            routes = [*routes, _compared_route(anchored)]
        else:
            tried = [*tried, "compared"]
        found = cut.get(container)
        if found is not None and (low, high) in found.blocks:
            routes = [*routes, _block_route(found, low, high)]
        else:
            tried = [*tried, "block"]
        judged = judge(routes)
        rows.append(
            Row(
                subject=SUBJECT,
                key=f"save.{container}[{low}..{high}]",
                name=judged.name,
                verdict=judged.verdict,
                confidence=judged.confidence,
                source=judged.source,
                routes=tuple(routes),
                tried=tuple(tried) if judged.verdict is Verdict.UNREACHABLE else (),
                impact=seen.get((container, low, high), 0),
                note=note,
            )
        )
    return rows


def _recorded_row(entry: SaveIndex, impact: int, note: str) -> Row:
    """One span somebody has already written into the overrides."""
    route = Route(
        origin=entry.source,
        strength=Strength.STRONG if entry.is_confirmed else Strength.WEAK,
        name=entry.name,
        evidence=entry.evidence,
    )
    return Row(
        subject=SUBJECT,
        key=f"save.{entry.container}[{entry.path[0]}..{entry.last}]",
        name=entry.name,
        verdict=Verdict.CONFIRMED if entry.is_confirmed else Verdict.PROPOSED,
        confidence=1.0 if entry.is_confirmed else 0.7,
        source=entry.source,
        routes=(route,),
        tried=(),
        impact=impact,
        note=note,
    )
