"""Which bonus a stat's grant reads, and what the stats say of each."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass

from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey, StatBonus


@dataclass(frozen=True, slots=True)
class Feeds:
    """What the stats say of each bonus they read: the named stats it feeds, in order; those
    only stored or summed over what is worn (``secondary``); and those worn."""

    stats: dict[BonusKey, list[str]]
    secondary: set[BonusKey]
    worn: set[BonusKey]


def feeds_of(stats: Iterable[StatBonus]) -> Feeds:
    """:class:`Feeds` over ``stats``' grants."""
    held = list(stats)
    fed: dict[BonusKey, list[str]] = defaultdict(list)
    for stat in held:
        for grant in stat.grants:
            if stat.name and stat.name not in fed[grant.bonus]:
                fed[grant.bonus].append(stat.name)
            fed.setdefault(grant.bonus, [])
    read = {grant.bonus for stat in held for grant in stat.grants if not (grant.into or grant.equipment)}
    worn = {grant.bonus for stat in held for grant in stat.grants if grant.equipment}
    return Feeds(dict(fed), {one for one in fed if one not in read}, worn)
