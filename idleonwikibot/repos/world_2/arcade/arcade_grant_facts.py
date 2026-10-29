"""What each Arcade reward hands out, from the code that grants it."""

from __future__ import annotations

from idleonwikibot.facts.world_2.arcade.arcade_grants import ARCADE_GRANTS
from idleonwikibot.models.world_2.arcade.arcade_grant import ArcadeGrant, ArcadeGrantItem
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class ArcadeGrantFacts(Repository[ArcadeGrant]):
    """One row per reward id the Arcade's grant event names, keyed by the id."""
    place = Place("Arcade")

    def build(self) -> None:
        fact = self.fact(ARCADE_GRANTS)
        if fact is None:
            return
        for reward, grant in fact.grants.items():
            try:
                row = ArcadeGrant(
                    items=ArcadeGrantItem.from_records(grant.items),
                    upper=grant.upper,
                    slots=grant.slots,
                    currencies=grant.currencies,
                    gems=grant.gems,
                    money=grant.money,
                    placed=grant.placed,
                    portal=grant.portal,
                    id=reward,
                )
            except ValueError as error:
                self.version.problem(f"{ARCADE_GRANTS.name} {reward}: {error}")
                continue
            self.add(reward, row)
