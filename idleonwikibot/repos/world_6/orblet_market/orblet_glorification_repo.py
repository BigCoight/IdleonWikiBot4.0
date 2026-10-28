"""Glorification: what buying it takes, does and says."""

from __future__ import annotations

from idleonwikibot.facts.world_6.orblet_market.orblet_glorification import (
    ORBLET_GLORIFICATION,
)
from idleonwikibot.models.world_6.orblet_market.orblet_glorification import (
    OrbletGlorification,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.orblet_market.orblet_market_price_repo import (
    OrbletMarketPriceRepo,
)


class OrbletGlorificationRepo(Repository[OrbletGlorification]):
    """One row, keyed by the upgrade's row, from the ``orblet_glorification`` code fact.

    **The price a purchase takes is read at the level it sets**, where the
    purchase sets the level before paying: the shop's price at that level
    (`OrbletMarketPriceRepo`), not the one it shows before the first purchase.
    """
    place = Place("Orblet Market")

    prices: OrbletMarketPriceRepo

    def build(self) -> None:
        found = self.fact(ORBLET_GLORIFICATION)
        if found is None:
            return
        position = int(found.upgrade)
        priced = [one for one in self.prices.as_list if one.position == position]
        level = int(found.level_set)
        if len(priced) != 1 or len(priced[0].prices) <= level:
            self.version.problem(f"{type(self).__name__}: Orblet Shop row {position} has no price at level {level}")
            return
        prices = priced[0].prices
        paid_at = level if found.set_before_paying else 0
        texts = found.texts
        try:
            row = OrbletGlorification(
                position=position,
                name=priced[0].name,
                level_set=level,
                set_before_paying=bool(found.set_before_paying),
                price=prices[paid_at],
                shown_price=prices[0],
                chance=found.chance,
                offer=texts.offer,
                glorified=texts.glorified,
                no_outpost=texts.no_outpost,
            )
        except ValueError as error:
            self.version.problem(f"{ORBLET_GLORIFICATION.name}: {error}")
            return
        self.add(str(position), row)
