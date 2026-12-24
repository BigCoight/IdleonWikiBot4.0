"""The Royal Guardian's page rows: each written Royal Statue, each obtainable Statue Flair, each reachable
outpost."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import Count, ItemId, Numeric


class RoyalStatueListing(Model):
    """A Royal Statue the game has written: its name, text, how its bonus grows, and what restoring and
    enchanting it takes."""

    index: Count
    name: str | None
    text: str
    base_bonus: Numeric
    bonus_per_level: Numeric
    restore_item: ItemId
    restore_chance: Numeric
    enchant_item: ItemId
    enchant_chance: Numeric
    enchant_rule: str
    per_try: Count

    class Meta:
        hide = ("index",)

    def render(self) -> str:
        return self.name or self.text


class RoyalStatueOdds(RoyalStatueListing):
    """A Royal Statue with ``StatueUpgOdds`` by its level ``L``: the chance of one enchant from level 1 up."""

    odds: RulePrice | None = None


class FlairCost(Model):
    """The marbles one tier of a flair costs."""

    cost: Numeric


class StatueFlairListing(Model):
    """An obtainable statue's flair, numbered from 1: the statue's item, its marble, each tier's cost and
    multiplier, and the Armory upgrade that unlocks flairs."""

    position: Count
    statue: ItemId
    marble: ItemId
    costs: list[FlairCost]
    multis: list[Numeric]
    unlocked_by: str

    class Meta:
        hide = ("position",)

    def render(self) -> str:
        return f"{self.statue}: {self.marble}"


class FlairScreenRow(Model):
    """What every flair shares: each tier's multiplier, and the Armory upgrade that unlocks flairs."""

    multis: list[Numeric]
    unlocked_by: str

    def render(self) -> str:
        return self.unlocked_by


class OutpostListing(Model):
    """An outpost map the kingdom reaches, numbered from 1: its name, its world, and the kills that clear it."""

    position: Count
    map: str
    world: str | None
    kills: Numeric

    class Meta:
        hide = ("position",)

    def render(self) -> str:
        return self.map
