"""The notes on the bonuses of a stat's totals that the game's text does not tell.

A ``[[total]]`` in ``overrides/names/bonus_terms.toml`` may name a ``factor``: a
term the game multiplies into that total alone (the Silver Jellyfish's Obol MISC
scales what obols add, ``TotalStatsDN2``). The game's text reads as if it scaled
more, so the bonus's entry says what it multiplies, the kinds of item the total
sums, named as the bonus lists name them.

A total the game sets anew from each row rather than adding the rows up notes on each
row's entry that only the last one counts: the Cape Vine's ``CapeVineBonTOT`` where
``cape_vine_rules`` records a ``stat_start`` other than the total (each stat set from the
Hat Rack's total plus one cape's). Where the capes add up, no note is drawn.
"""

from __future__ import annotations

from collections.abc import Callable, Hashable, Mapping, MutableMapping

from idleonwikibot.core.bonuses.resolve import equipment_totals
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus, StatBonusGrant
from idleonwikibot.repos._core.places import place_of
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.views.set_anew_totals import set_anew_rules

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


def last_only_note(stats: list[str], start: str) -> str:
    """The note on a row of a total each row sets anew: ``start`` names the total it is set from."""
    return (f"The game's code counts only the last one deposited: it sets {listed(spaced(one) for one in stats)} "
            f"to the {start}'s total plus that one's own, rather than adding them up.")


def add_total_notes[Key: Hashable](source: Source, stats: list[StatBonus],
                                   entries: Mapping[Key, MutableMapping[str, object]],
                                   kinds: Mapping[str, tuple[str, str]], key_of: Callable[[StatBonusGrant], Key]) -> None:
    """:func:`add_factor_notes`, then the note on each row of a total the game sets anew, in place.

    Raises:
        ValueError: If the total a rule sets from has no ``[[total]]`` to name it by.
    """
    add_factor_notes(stats, entries, kinds, key_of)
    totals = equipment_totals()
    classes = {one.__name__: one for one in all_repositories()}
    for rule in set_anew_rules(source.loader):
        total, start_total = rule.total.rpartition(".")[2], rule.stat_start.rpartition(".")[2]
        start = next((one for one in totals if one.total == start_total), None)
        if start is None:
            raise ValueError(f"{rule.total} is set from {rule.stat_start}, which no [[total]] names")
        note = last_only_note(rule.stats, place_of(classes[start.repository]).system)
        for stat in stats:
            for grant in stat.grants:
                entry = entries.get(key_of(grant)) if grant.term.startswith(f"{total}[") else None
                if entry is not None:
                    entry["note"] = note
