"""Each Arcade reward's expected count per ball launched, totalled over its items."""

from __future__ import annotations

from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.world_2.arcade.arcade_odds_total import (
    ArcadeOddsItem,
    ArcadeOddsTotal,
)
from idleonwikibot.models.world_2.arcade.arcade_reward import picture_number
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import ArcadeOddsRepo


class ArcadeOddsTotalRepo(Repository[ArcadeOddsTotal]):
    """Each reward's expected count per ball launched (`ArcadeOddsRepo`), totalled over its items,
    the likeliest first; a reward that hands out one of several keeps each item's own."""

    place = Place("Arcade")

    odds: ArcadeOddsRepo

    def build(self) -> None:
        totals: dict[str, float] = {}
        items: dict[str, list[ArcadeOddsItem]] = {}
        for one in self.odds.as_list:
            totals[one.reward] = totals.get(one.reward, 0.0) + one.per_launch
            if one.item:
                items.setdefault(one.reward, []).append(ArcadeOddsItem(item=ItemId(one.item), per_launch=one.per_launch))
        for reward in sorted(totals, key=totals.__getitem__, reverse=True):
            self.add(reward, ArcadeOddsTotal(id=reward, picture=picture_number(reward), per_launch=totals[reward],
                                             items=items.get(reward, [])))
