"""``Module:RoyalGuardian/data.json``: the Royal Statues, the Orblet Shop, Statue Flairs and outposts.

- **statues** (`RoyalStatueShop`): each statue the game has written. The game's text keeps its marks:
  ``}`` is the statue's multiplier, ``1 + bonus/100`` with the bonus growing from level 1, published as its
  curve in the level. An enchant's chance is published as its tries by level.
- **orblets** (`OrbletShopListingRepo`): each upgrade with ``OrbletMarketCost`` as a formula on ``L`` and summed
  to its highest level; on Glorification's row, what a purchase takes and the texts the shop shows in its place.
- **flairs** (`StatueFlairListingRepo`): named by the statue's item; a statue whose marble drops nowhere the
  kingdom reaches is left out.
- **outposts** (`OutpostListingRepo`): each map's name and world; a map in a world the kingdom does not reach,
  or whose name the game has not written, is left out.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.curves import PerLevel
from idleonwikibot.core.wiki.royal_words import (
    enchant_line,
    enchant_tries,
    flair_intro,
    glory_price_note,
    statue_curve,
    statue_name,
    tier_heads,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.task_words import label
from idleonwikibot.repos._core.places import ALL_SYSTEMS
from idleonwikibot.repos.world_1.statues import index as flair_repos
from idleonwikibot.repos.world_6.orblet_market import index as orblet_repos
from idleonwikibot.repos.world_6.royal_armory import index as armory
from idleonwikibot.repos.world_6.royal_statues import index as royal
from idleonwikibot.repos.world_6.royal_statues.royal_listing_repo import (
    RoyalStatueShopRow,
)


class StatueShown(d.Shown[RoyalStatueShopRow]):
    """A statue's number from 1, its name, its multiplier as a curve, and its enchant chance's rule and tries by level."""

    number: str
    shown_name: str
    curve: PerLevel
    enchant_line: str
    enchant_tries: str | None

    @classmethod
    def of(cls, one: RoyalStatueShopRow, source: Source, **given: object) -> StatueShown:
        return super().of(one, source, number=label(one.index + 1), shown_name=statue_name(one.name, one.index),
                          curve=statue_curve(one.base_bonus, one.bonus_per_level),
                          enchant_line=enchant_line(one.enchant_rule, one.index),
                          enchant_tries=enchant_tries(one.odds, source))


class OrbletShown(d.Shown[orblet_repos.OrbletOfferRow]):
    """An upgrade's level box, and Glorification's price as the shop words it."""

    level_box: float | None
    price_note: str | None

    @classmethod
    def of(cls, one: orblet_repos.OrbletOfferRow, source: Source, **given: object) -> OrbletShown:
        return super().of(one, source, level_box=one.max_level, price_note=glory_price_note(one.shown_price, one.price))


class FlairShown(d.Shown[flair_repos.StatueFlairListing]):
    """Each tier's heading."""

    tier_heads: list[str]

    @classmethod
    def of(cls, one: flair_repos.StatueFlairListing, source: Source, **given: object) -> FlairShown:
        return super().of(one, source, tier_heads=tier_heads(one.multis))


class FlairScreen(d.Shown[flair_repos.FlairScreenRow]):
    """The flairs' tier headings and introduction."""

    tier_heads: list[str]
    intro: str

    @classmethod
    def of(cls, one: flair_repos.FlairScreenRow, source: Source, **given: object) -> FlairScreen:
        return super().of(one, source, tier_heads=tier_heads(one.multis), intro=flair_intro(one.unlocked_by))


#: The orblet fields only the price note and the cost read.
ORBLET_HIDDEN = ("index", "levels", "shown_price")


class RoyalGuardian(d.Subject):
    """The Royal Guardian's statues, shop, flairs and outposts."""

    place = d.Place(ALL_SYSTEMS)
    table_notes = False

    # A statue's } is 1 + bonus / 100, the bonus growing from level 1.
    statues = d.Table(royal.RoyalStatueShop, key="number", row=StatueShown,
                      hidden=("index", "name", "base_bonus", "bonus_per_level", "enchant_rule", "odds"),
                      names={"shown_name": "shown_name", "restore_item": "restore_item",
                             "restore_chance": "restore_chance", "enchant_item": "enchant_item",
                             "enchant_chance": "enchant_chance", "per_try": "per_try", "enchant_line": "enchant_line",
                             "enchant_tries": "enchant_tries"})
    # Glorification's row: what every purchase takes, and the three texts the shop shows in place of its description.
    orblets = d.Table(orblet_repos.OrbletShopListingRepo, key="position", row=OrbletShown, hidden=ORBLET_HIDDEN,
                      written=("max_level", "level_box", "cost", "cost_to_max", "offer", "glorified", "no_outpost",
                               "price", "price_note"),
                      names={"bonus_per_level": "per_level", "description": "text", "max_level": "max_level", "level_box": "level_box",
                             "cost": "cost_formula", "cost_to_max": "cost_to_max", "no_outpost": "no_outpost",
                             "price_note": "price_note"})
    # A grid of costs compared down its columns: a table, not cards.
    flairs = d.Table(flair_repos.StatueFlairListingRepo, key="position", row=FlairShown,
                     hidden=("multis", "unlocked_by"), names={"tier_heads": "tier_heads"})
    flair_screen = d.Values(flair_repos.FlairScreenRepo, table="flairs", one=True, under="", row=FlairScreen,
                            hidden=("multis", "unlocked_by"), names={"tier_heads": "tier_heads"})
    outposts = d.Table(armory.OutpostListingRepo, key="position")
