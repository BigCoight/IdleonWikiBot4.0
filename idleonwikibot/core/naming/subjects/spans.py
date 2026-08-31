"""Every resolved span of save slots, and whether the group can be named.

A loop walking ``save.TowerInfo[9]`` through ``[17]`` is written on the loop's
header as ``save.TowerInfo[9..17]``, and the group is a thing in its own right:
nine slots that are one feature. **A span's name and its members' names are not
the same claim.** Calling the range "Tower upgrade levels" says nothing about
what slot 11 holds, and naming slot 11 says nothing about the range.

Two routes reach a span, and one of them is a person.

**Written down.** An entry in ``overrides/names/save_indexes/`` spelled
``span = [20, 99]`` names the group directly, with its evidence. That is the
route that matters, because of *why* the derived one so rarely fires: every
other naming route in this package keys on a slot being read **individually**
somewhere the game attaches a word to it, and a span is by definition read only
in bulk inside a loop. Measured across the corpus, in every container that has a
span the named indices sit outside it -- Divinity names 24, 25, 26, 27 and 39
against a span of 12..23; FarmUpg names 1 and 19 against a span starting at 20.
This is a structural blind spot rather than an oversight, and no amount of
re-running the other routes fills it.

**Derived from the members.** Where every slot in the range carries a name and
those names share a word, the shared word is what the group is. Anything less is
``unreachable`` -- and `save.TowerInfo[9..17]` is the worked example the
maintainer gave, because **`TowerInfo` has one indexed write in the whole bundle
and `idleon-efficiency` names no `Tower` index.** Nine slots, no route, and the
answer is to say so rather than to invent one.

A written-down entry is not re-judged against the derived route. It is a
person's answer with evidence attached, and a second opinion computed beside it
could only agree pointlessly or contradict the file that is meant to settle it.

Spans are read back out of the rendered corpus rather than re-derived. That is
where they exist: `logic.spans` writes one onto a loop header while it is
rewriting, and the header is the only place the range is stated.
"""

from __future__ import annotations

import re
from collections.abc import Iterable

from idleonwikibot.core.naming.verdicts import (
    Route,
    Row,
    Strength,
    Verdict,
    judge,
    words,
)
from idleonwikibot.repos.overrides import SaveIndex, save_indexes, save_spans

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


def collect(formulas: Iterable[str]) -> list[Row]:
    """Every span the corpus renders, judged on whether the group has a name.

    Args:
        formulas: The deciphered rules' text.
    """
    seen = _rendered(formulas)
    recorded = save_indexes()
    written_down = save_spans()
    rows: list[Row] = []
    for container, low, high in sorted(seen):
        members = [
            recorded.get((container, (index,))) for index in range(low, high + 1)
        ]
        named = sum(1 for entry in members if entry is not None)
        note = f"{high - low + 1} slots, {named} of them named"
        entry = written_down.get((container, low, high))
        if entry is not None:
            # Somebody has written this span down, so the derived routes are not
            # consulted at all. They exist to reach a span nobody has named; a
            # recorded entry is a person's answer with its evidence attached,
            # and re-deriving beside it would either agree pointlessly or
            # disagree with the file that is meant to be authoritative.
            rows.append(_recorded_row(entry, seen[(container, low, high)], note))
            continue
        routes, tried = _member_routes(members, low, high)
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
                impact=seen[(container, low, high)],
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
