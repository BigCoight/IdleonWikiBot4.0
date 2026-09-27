"""The villagers' own tables: Minau's measurements, Bolaia's studies, the Well's sediments.

All three are entries of `HolesInfo` (see :mod:`.holes_info`), read by
position.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.caverns.holes_info import (
    CAVERN_NAMES,
    MEASUREMENT_BONUSES,
    MEASUREMENT_CURRENCY,
    MEASUREMENT_STAT,
    MEASUREMENT_STATS,
    SEDIMENT_ROCKS,
    STUDY_BONUSES,
    STUDY_VALUES,
    UNMADE,
    holes_info,
    number,
    said,
)

#: Studies whose bonus is not the level times the value (``StudyBolaiaBonuses``):
#: Bravery's is ``min(32, 12 + level * value)``, Justice's ``50 + level * value``.
STUDY_BASE = {3: 12, 9: 50}
STUDY_CAP = {3: 32}


def measurement_rows(source: Source) -> list[dict[str, Any]]:
    """Every measurement Minau offers: what it gives, the stat that multiplies
    it, and the resource it is paid in."""
    info = holes_info(source)
    stats = info[MEASUREMENT_STATS]
    return [
        {
            "position": at,
            "bonus": said(bonus),
            "statIndex": int(info[MEASUREMENT_STAT][at]),
            "stat": said(stats[int(info[MEASUREMENT_STAT][at])]),
            "currency": int(info[MEASUREMENT_CURRENCY][at]),
        }
        for at, bonus in enumerate(info[MEASUREMENT_BONUSES])
    ]


def study_rows(source: Source) -> list[dict[str, Any]]:
    """Every cavern Bolaia can study, and what a study level gives there.

    A cavern the game has not made (named ``BRUH``) is left out. ``base`` and
    ``cap`` are set on the two studies that have them.
    """
    info = holes_info(source)
    names, bonuses, values = info[CAVERN_NAMES], info[STUDY_BONUSES], info[STUDY_VALUES]
    rows = []
    for at, bonus in enumerate(bonuses):
        if at >= len(names) or names[at] == UNMADE:
            continue
        row: dict[str, Any] = {
            "cavern": at,
            "name": said(names[at]),
            "bonus": said(bonus),
            "perLevel": number(values[at]),
        }
        if at in STUDY_BASE:
            row["base"] = STUDY_BASE[at]
        if at in STUDY_CAP:
            row["cap"] = STUDY_CAP[at]
        rows.append(row)
    return rows


def sediment_rows(source: Source) -> list[dict[str, Any]]:
    """The Well's sediments, and the rocks cleared that open each."""
    return [
        {"sediment": at, "rocks": number(rocks)}
        for at, rocks in enumerate(holes_info(source)[SEDIMENT_ROCKS])
    ]
