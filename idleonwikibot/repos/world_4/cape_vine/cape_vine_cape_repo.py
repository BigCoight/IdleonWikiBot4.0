"""CapeVineCapeRepo."""

from __future__ import annotations

from idleonwikibot.facts.world_4.cape_vine.cape_vine_rules import CAPE_VINE_RULES
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.stand_item_repo import Stand, StandItemRepo


class CapeVineCapeRepo(StandItemRepo):
    """Every cape the Cape Vine takes: an item of the kind its code names whose craft level is not
    the mark of an item it never takes, each with the stats the code lists and its two bonus slots."""

    place = Place("Cape Vine")

    def stand(self) -> Stand | None:
        rules = self.fact(CAPE_VINE_RULES)
        if rules is None:
            return None
        return Stand(kind=rules.kind, uncraftable=rules.uncraftable, stats=rules.stats, auto_skipped=rules.auto_skipped)
