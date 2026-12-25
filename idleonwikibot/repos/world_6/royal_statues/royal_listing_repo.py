"""The Royal Guardian's statues, Statue Flairs and outposts as its page lists them."""

from __future__ import annotations

from idleonwikibot.facts.world_6.royal_guardian_rules import ROYAL_GUARDIAN_RULES
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.general.maps.map import Map
from idleonwikibot.models.world_1.statues.statue_flair import StatueFlair
from idleonwikibot.models.world_6.royal_statues.royal_listing import (
    FlairCost,
    FlairScreenRow,
    OutpostListing,
    RoyalStatueListing,
    StatueFlairListing,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.items.item_block_repos import StatueEntryRepo
from idleonwikibot.repos.world_1.statues.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.world_1.statues.statue_repo import StatueRepo
from idleonwikibot.repos.world_6.royal_armory.royal_outpost_repo import RoyalOutpostRepo
from idleonwikibot.repos.world_6.royal_statues.royal_statue_repo import RoyalStatueRepo


class RoyalStatueListingRepo(Repository[RoyalStatueListing]):
    """Each statue of `RoyalStatueRepo` the game has written (a bare number is its placeholder), keyed by its
    position from 0."""

    place = Place("Royal Statues")

    statues: RoyalStatueRepo

    def build(self) -> None:
        for one in self.statues.as_list:
            if one.placeholder:
                continue
            self.add(str(one.index), RoyalStatueListing.from_record(
                one, text=str(one.description), restore_item=ItemId(one.restore_item),
                enchant_item=ItemId(one.enchant_item), per_try=one.items_per_try))


class RoyalStatueShopRow(RoyalStatueListing):
    """A Royal Statue with ``StatueUpgOdds`` by its level ``L``: the chance of one enchant from level 1 up."""

    odds: RulePrice | None = None


class RoyalStatueShop(Combined[RoyalStatueShopRow]):
    """Each statue of `RoyalStatueListingRepo` with its enchant's chance by level."""

    primary = RoyalStatueListingRepo
    joins = (Join(Rule(ROYAL_GUARDIAN_RULES, "StatueUpgOdds", over=RoyalStatueListingRepo, args=("index",),
                       mode=Mode.PRICED), into="odds"),)


class StatueFlairListingRepo(Repository[StatueFlairListing]):
    """Each obtainable flair of `StatueFlairRepo`, keyed by its place from 1, named by its statue's item: the
    item (`StatueEntryRepo`) whose statue is the flair's row of `StatueRepo`. A flair whose statue no item
    carries is a problem, and is left out."""

    place = Place("Statues")

    flairs: StatueFlairRepo
    statue_rows: StatueRepo
    statue_items: StatueEntryRepo

    def build(self) -> None:
        rows = self.statue_rows.as_list
        position = 0
        for one in self.flairs.as_list:
            if not one.obtainable:
                continue
            item = self._item(rows[one.statue]) if one.statue < len(rows) else None
            if item is None:
                self.version.problem(f"StatueFlairListingRepo: no item carries statue {one.statue}")
                continue
            position += 1
            self.add(str(position), self._listing(one, position, item))

    @staticmethod
    def _listing(one: StatueFlair, position: int, item: str) -> StatueFlairListing:
        return StatueFlairListing(
            position=position, statue=ItemId(item), marble=ItemId(one.marble), unlocked_by=one.unlocked_by,
            costs=[FlairCost(cost=tier.cost) for tier in one.tiers], multis=[tier.exp_multi for tier in one.tiers])

    def _item(self, statue: object) -> str | None:
        return next((one.item for one in self.statue_items.as_list if one.statue == statue), None)


#: The flair screen's one row.
SCREEN = "flairs"


class FlairScreenRepo(Repository[FlairScreenRow]):
    """One row, keyed `SCREEN`: what the first flair of `StatueFlairListingRepo` gives every flair."""

    place = Place("Statues", plumbing=True)

    listed: StatueFlairListingRepo

    def build(self) -> None:
        first = next(iter(self.listed.as_list), None)
        if first is not None:
            self.add(SCREEN, FlairScreenRow.from_record(first))


def maps_by_id(maps: MapRepo) -> dict[int, Map]:
    """Every map slot by its id."""
    return {int(one.id): one for one in maps.as_list}


class OutpostListingRepo(Repository[OutpostListing]):
    """Each outpost of `RoyalOutpostRepo` in a world the kingdom reaches, keyed by its place from 1, with its
    map's name and world (`MapRepo`); a map whose name the game has not written is left out."""

    place = Place("Royal Armory")

    outposts: RoyalOutpostRepo
    maps: MapRepo

    def build(self) -> None:
        by_id = maps_by_id(self.maps)
        position = 0
        for one in self.outposts.as_list:
            found = by_id.get(one.map_id)
            if not one.world_reached or (found is not None and is_placeholder(str(found.name))):
                continue
            position += 1
            named = str(found.name) if found is not None else ""
            self.add(str(position), OutpostListing(
                position=position, map=named or one.map, world=found.world if found is not None else None,
                kills=one.kills))
