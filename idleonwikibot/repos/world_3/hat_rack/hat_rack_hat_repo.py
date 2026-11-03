"""HatRackHatRepo."""

from __future__ import annotations

from idleonwikibot.facts.world_3.hat_rack.hat_rack_rules import HAT_RACK_RULES
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.stand_item_repo import Stand, StandItemRepo


class HatRackHatRepo(StandItemRepo):
    """Every hat the Hat Rack takes: an item of the type and kind its code names whose craft level is
    not the mark of an item it never takes, each with the stats the code lists and its two bonus slots."""

    place = Place("Hat Rack")

    def stand(self) -> Stand | None:
        rules = self.fact(HAT_RACK_RULES)
        if rules is None:
            return None
        return Stand(kind=rules.kind, uncraftable=rules.uncraftable, stats=rules.stats, item_type=rules.item_type)
