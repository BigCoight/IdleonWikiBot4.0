"""``Module:Bonuses/data.json``: every bonus the game's stat formulas read, by name.

`StatBonusRepo` lists, for each stat, the game rows its formula reads and the
game's words for each. This page holds each of those rows once, under the name
a list calls it by, and each named stat's list of them, so
``{{BonusModifiers|bonuses=Iron Ore Card, Golden Peanut}}`` and
``{{BonusModifiers|stat=Mining Efficiency}}`` draw from the same rows.

A stat's ``percent`` lists the bonuses its formula multiplies it by as a
percentage (``1 + (…)/100``), so a list can draw the flat half or the percent
half of a stat (``% AGI`` apart from ``Base AGI``) by the game's arithmetic.

**A bonus is a row and the effect read from it**: a post office box is three
bonuses, one per slot; an item read for two misc stats is two. Where two
bonuses would share a name, the name is told apart by the box's bonus number,
then by the first named stat the bonus feeds ("Bonus Ballot (Mining
Efficiency)"), then by the row's key.

How each system's row reads on the wiki -- its name, system, page, picture and
curve -- is ``overrides/wiki/bonus_systems.toml``. The text is the game's,
marks and all; the module fills them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.effect_notes import summed_notes
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject
from idleonwikibot.repos._core.places import ALL_SYSTEMS, Place
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_views
from idleonwikibot.subjects._core.bonus_entries import bonus_entries
from idleonwikibot.subjects.all_systems.bonus_list import listing, stat_list


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Every bonus by name, each named stat's list of them, and each view's."""
    stats = source.repo(StatBonusRepo).as_list
    bonuses, names = bonus_entries(source, stats, summed_notes(stats))
    by_rule = {one.id: one.name for one in stats}
    by_id = {one.id: one for one in stats}
    lists: dict[str, dict[str, Any]] = {}
    for stat in stats:
        if stat.name:
            lists[stat.name] = stat_list(stat, stat.grants, stat.includes, bonuses, names, by_rule)
    for view in stat_views():
        viewed = by_id.get(view.rule)
        if viewed is None:
            continue
        grants = [one for one in viewed.grants if one.target == view.target]
        held = next((one.includes for one in viewed.targets if one.id == view.target), [])
        listed = stat_list(viewed, grants, held, bonuses, names, by_rule)
        listed["only"] = listing()["targets"].get(view.target, view.target)
        listed.pop("targets", None)
        # A place says something of a view only where the view's own rows count
        # there; its named stats are read for every hit, not for this target's.
        listed["places"] = [place for place in listed.get("places", []) if place["bonuses"]]
        for place in listed["places"]:
            place.pop("includes", None)
        if not listed["places"]:
            del listed["places"]
        lists[view.name] = listed
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "bonuses": bonuses,
        "stats": dict(sorted(lists.items())),
    }


class Bonuses(Subject):
    """``Module:Bonuses/data.json``'s keys as they stand: Module:Bonuses reads them by
    name, and the page has no tables."""

    place = Place(ALL_SYSTEMS)

    def module_keys(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        # A vial is drawn as the game draws it: its bottle, the item, the bottle's overlay.
        drawn = listing()
        found["vial"] = {"bottle": asset_file(drawn["vial_bottle"]) or "", "overlay": asset_file(drawn["vial_overlay"]) or ""}
        return found
