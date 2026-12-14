"""The note on a bonus that multiplies one total of a stat, not the whole stat.

A ``[[total]]`` in ``overrides/names/bonus_terms.toml`` may name a ``factor``: a
term the game multiplies into that total alone (the Silver Jellyfish's Obol MISC
scales what obols add, ``TotalStatsDN2``). The game's text reads as if it scaled
more, so the bonus's entry says what it multiplies, the kinds of item the total
sums, named as the bonus lists name them.
"""

from __future__ import annotations

from collections.abc import Callable, Hashable, Mapping, MutableMapping

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant

#: The condition a ``where`` keeps item types by.
TYPE_FIELD = "specific.Type"


def where_kinds(where: str) -> list[str]:
    """The item types a ``where`` keeps by ``specific.Type=a|b``; none where it names none."""
    for condition in where.split("&"):
        path, _, value = condition.partition("=")
        if path.strip() == TYPE_FIELD:
            return [one.strip() for one in value.split("|")]
    return []


def add_factor_notes[Key: Hashable](stats: list[StatBonus], entries: Mapping[Key, MutableMapping[str, object]],
                     kinds: Mapping[str, tuple[str, str]], key_of: Callable[[StatBonusGrant], Key]) -> None:
    """Set ``note`` on the entry of each bonus a total's ``factor`` reads, in place.

    ``kinds`` names an item type as the lists do (``Circle Obol`` -> ``Obols``);
    ``key_of`` finds a grant's entry.
    """
    for total in equipment_totals():
        summed = sorted({kinds.get(kind, (kind, ""))[0] for kind in where_kinds(total.where)})
        if not (total.factor and summed):
            continue
        for stat in stats:
            for grant in stat.grants:
                entry = entries.get(key_of(grant)) if grant.term == total.factor else None
                if entry is not None:
                    entry["note"] = f"Multiplies only what {listed(summed).lower()} add to a stat, not the whole stat."
