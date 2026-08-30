"""Every resolved span of save slots, and whether the group can be named.

A loop walking ``save.TowerInfo[9]`` through ``[17]`` is written on the loop's
header as ``save.TowerInfo[9..17]``, and the group is a thing in its own right:
nine slots that are one feature. **A span's name and its members' names are not
the same claim.** Calling the range "Tower upgrade levels" says nothing about
what slot 11 holds, and naming slot 11 says nothing about the range.

The only route to a span's name is its members: where every slot in the range
carries a name and those names share a word, the shared word is what the group
is. Anything less is ``unreachable`` -- and `save.TowerInfo[9..17]` is the
worked example the maintainer gave, because **`TowerInfo` has one indexed write
in the whole bundle and `idleon-efficiency` names no `Tower` index.** Nine
slots, no route, and the answer is to say so.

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
from idleonwikibot.repos.overrides import save_indexes

SUBJECT = "slot span"

#: ``save.TowerInfo[9..17]`` as the loop header writes it.
_SPAN = re.compile(r"\bsave\.(\w+)\[(\d+)\.\.(\d+)\]")

#: How wide a span may be before its members are not worth asking about. A loop
#: over four hundred slots is a container, not a feature, and the shared word its
#: members would produce says only what the container is called.
WIDEST = 64


def collect(formulas: Iterable[str]) -> list[Row]:
    """Every span the corpus renders, judged on whether the group has a name.

    Args:
        formulas: The deciphered rules' text.
    """
    seen: dict[tuple[str, int, int], int] = {}
    for formula in formulas:
        for span in {
            (m.group(1), int(m.group(2)), int(m.group(3)))
            for m in _SPAN.finditer(formula)
        }:
            seen[span] = seen.get(span, 0) + 1

    recorded = save_indexes()
    rows: list[Row] = []
    for (container, low, high) in sorted(seen):
        members = [
            recorded.get((container, (index,))) for index in range(low, high + 1)
        ]
        named = [entry for entry in members if entry is not None]
        routes: list[Route] = []
        tried: list[str] = []

        if not named:
            tried.append("members")
        elif len(named) < len(members):
            tried.append("members")
            routes.append(
                Route(
                    origin="members",
                    strength=Strength.WEAK,
                    name=None,
                    evidence=f"{len(named)} of {len(members)} slots in the range "
                    "carry a name, so nothing is true of the whole group",
                )
            )
        elif high - low + 1 > WIDEST:
            tried.append("members")
        else:
            shared = set.intersection(*(words(entry.name) for entry in named))
            if shared:
                routes.append(
                    Route(
                        origin="members",
                        strength=Strength.WEAK,
                        name=" ".join(sorted(shared)),
                        evidence=f"every slot from {low} to {high} is named, and "
                        f"all {len(named)} names share {sorted(shared)}",
                    )
                )
            else:
                tried.append("members")
                routes.append(
                    Route(
                        origin="members",
                        strength=Strength.WEAK,
                        name=None,
                        evidence=f"all {len(named)} slots are named and the names "
                        "share no word, so the group is not one thing",
                    )
                )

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
                note=f"{high - low + 1} slots, {len(named)} of them named",
            )
        )
    return rows
