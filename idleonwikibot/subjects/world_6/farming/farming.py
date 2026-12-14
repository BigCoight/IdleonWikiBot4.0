"""``Module:Farming/data.json``: Farming's seeds, crops, land ranks and stickers.

- **Seeds** (`FarmingSeedRepo`, `FarmingCropRepo`): name, the crops each seed can
  grow, the Farming level it needs and its first crop's chance to evolve. That
  chance is the base every seed shares; ``SeedInfo`` column 5 of any seed but
  the first is not what the game reads.
- **Crops** (`FarmingCropRepo`): each crop by id, its seed and place in it, its
  chance to evolve, its growing time in seconds and its EXP, all before
  bonuses. The game names no crop.
- **Land ranks** (`FarmingLandRankUpgradeRepo`): each upgrade, the rank it needs, its
  value and the game's text; the fifth column's upgrades their max level, with
  every source that raises it at its most.
- **Max levels** (``max_levels``, :mod:`core.wiki.max_levels`): what raises the
  markets' and the fifth land rank column's max level, and the rows each reaches;
  and the Exotic Market's weekly purchases (``exoticPurchases``), its base and
  every source raising it.
- **Organic Labels** (``organic``, the ``organic_labels`` code fact): what a label
  multiplies a labelled Exotic Market upgrade's bonus and its levels a purchase by.
- **Stickers** (`FarmingStickerRepo`): each sticker, the seed it comes from, the
  game's text and its picture on the wiki.
- **Event stickers** (`FarmingEventStickerRepo`): the event-shop upgrades the
  Sticker Depot shows after them and counts in no total.
- **Markets** (`FarmingMarketUpgradeRepo`): each Day and Night Market upgrade in
  the game's order (the Day Market's eight, then the Night Market's), its text,
  amount per level, highest level, cost and cost growth, the crop it is paid in
  and how fast that crop moves on, and the crops found that open it. Its
  highest level is the game's with every source that raises it at its most
  (``ownMaxLevel`` the market's own), but for the upgrades the rule exempts.
- **Exotic Market** (`ExoticMarketUpgradeRepo`): each upgrade in the game's
  order, its text, the crop it is paid in, and its bonus curve in the shared
  curve shape: ``add`` (``per * level``), or ``decay`` (``x1 * level / (x2 +
  level)``, x2 the game's 1000) where the game marks it diminishing. The
  game's twenty placeholder rows (named ``NAME_MAGNI``) are left out.
"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki.curves import PerLevel, curve, fitted_curve
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.rule_formula import CostRead
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.upgrade_caps import cap_fields
from idleonwikibot.facts.world_6.farming.farming_market.market_cost_rule import (
    MARKET_COST as MARKET_COST_RULE,
)
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_6.farming.medal_seeds import MedalSeeds
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.rules.organic_labels_facts import OrganicLabelsFacts
from idleonwikibot.repos.world_6.farming.exotic_market.exotic_market_upgrade_repo import (
    ExoticMarketUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.farming_crop_repo import FarmingCropRepo
from idleonwikibot.repos.world_6.farming.farming_market.farming_market_upgrade_repo import (
    FarmingMarketUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.farming_seed_repo import FarmingSeedRepo
from idleonwikibot.repos.world_6.farming.land_ranks.farming_land_rank_upgrade_repo import (
    FarmingLandRankUpgradeRepo,
)
from idleonwikibot.repos.world_6.farming.medal_seeds_facts import MedalSeedsFacts
from idleonwikibot.repos.world_6.farming.stickers.farming_event_sticker_repo import (
    FarmingEventStickerRepo,
)
from idleonwikibot.repos.world_6.farming.stickers.farming_sticker_repo import (
    FarmingStickerRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_discovery_repo import (
    SpelunkingDiscoveryRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_tunnel_repo import (
    SpelunkingTunnelRepo,
)
from idleonwikibot.views.upgrade_caps import row_tops, upgrade_caps

#: The name the game gives its unfilled Exotic Market rows.
EXOTIC_PLACEHOLDER = "NAME_MAGNI"

#: The level at which a diminishing Exotic bonus reaches half its most:
#: the game's ``value * level / (1000 + level)``.
EXOTIC_HALF = pending(1000)


def exotic_curve(value: float, diminishing: bool) -> PerLevel:
    """An Exotic upgrade's bonus curve, in the shape every per-level fill shares."""
    if diminishing:
        return curve("decay", x1=value, x2=EXOTIC_HALF)
    return curve("add", per=value)


def picture(name: str) -> str:
    """A sticker's picture on the wiki: its name, as the files are uploaded."""
    return f"{name}.png"


#: ``MarketCostQTY``, read with an upgrade's level as ``L``. The rule reads row
#: ``i + 8t`` of ``MarketInfo``: an upgrade's place is passed as ``i``, with ``t``
#: 0, and the cuts each market tab adds are bound to none either way.
MARKET_COST = CostRead(MARKET_COST_RULE, "MarketCostQTY", "FarmUpg[Math.round(2+i+8*t)]")

#: The Emperor's and the Exotic Market's cuts, at none.
NO_MARKET_CUTS: dict[str, object] = {
    'Thingies("EmperorBon",2,0)': 0,
    'FarmingStuffs("ExoticBonusQTY",34,0)': 0,
    'FarmingStuffs("ExoticBonusQTY",35,0)': 0,
    'FarmingStuffs("ExoticBonusQTY",36,0)': 0,
    'FarmingStuffs("ExoticBonusQTY",37,0)': 0,
}


def market_cost_formula(source: Source, position: int, cost: float, growth: float) -> str:
    """A market upgrade's next level at level ``L``, before the Emperor's and the
    Exotic Market's cuts: the game's ``MarketCostQTY``."""
    lists = {"h": {"MarketInfo": {position: {4: cost, 5: growth}}}}
    return MARKET_COST.price(source, [0, position], {**NO_MARKET_CUTS, "CustomLists": lists}).formula


def _medal_lore(source: Source) -> dict[str, str | None] | None:
    """The Spelunking tunnel whose lore boss opens Medal seeds (`MEDAL_SEEDS`), and that boss: the
    tunnel's discovery at its boss depth."""
    found = source.repo(MedalSeedsFacts).row()
    tunnels = source.repo(SpelunkingTunnelRepo).as_list
    if found is None or found.tunnel >= len(tunnels):
        return None
    tunnel = tunnels[found.tunnel]
    boss = next((one for one in source.repo(SpelunkingDiscoveryRepo).as_list
                 if one.tunnel == found.tunnel and one.minimum_depth == tunnel.boss_depth), None)
    return {"tunnel": spaced(tunnel.name), "boss": spaced(boss.name) if boss is not None else None}


def _levelled(picker: MedalSeeds | None, seed: int) -> bool:
    """Whether the seed picker checks the Farming level for this seed."""
    return picker is None or picker.levelled is None or seed < picker.levelled


#: The branch answering an Exotic Market upgrade's amount.
EXOTIC = ("FarmingStuffs", "ExoticBonusQTY")

#: The rules that raise the market upgrades' and the fifth land rank column's max level.
MARKET_MAX, COLUMN_MAX = "FarmingStuffs.MarketMaxLV", "FarmingStuffs.LandRank5thColumnMaxLV"
#: The Exotic Market's weekly purchases, as the bonus flow names the rule.
EXOTIC_PURCHASES = "FarmingStuffs.ExoticPurchasesAllowed"


def _exempt(rule: dict[str, Any], at: int) -> bool:
    """Whether the market upgrade at ``at`` (the Day Market's first) is one the rule does not raise."""
    market, upgrade = divmod(at, rule["every"])
    return any(one["upgrade"] == upgrade and one.get("market", market) == market for one in rule.get("exempt", []))


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Farming's seeds, crops, land ranks, stickers and markets."""
    crops = source.repo(FarmingCropRepo).as_list
    caps = upgrade_caps(source, *EXOTIC, row_tops(source, *EXOTIC, 0))
    first = {one.seed: one.evolve_chance for one in crops if one.place == 0}
    medal = _medal_lore(source)
    picker = source.repo(MedalSeedsFacts).row()
    return {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "seeds": [
            {
                "name": spaced(one.name),
                "seed": one.seed_id,
                "crops": one.crop_id_max - one.crop_id_min + 1,
                # The seed picker checks the Farming level for the first seeds only; the
                # Medal seed it opens on a Spelunking lore boss alone (MEDAL_SEEDS).
                "level": one.level_req if _levelled(picker, one.seed_id) else None,
                "evolve": first.get(str(one.name), one.next_crop_chance),
                "lore": medal if picker is not None and one.seed_id == picker.medal else None,
            }
            for _key, one in source.repo(FarmingSeedRepo).items()
        ],
        "crops": [
            {
                "id": one.crop_id,
                "seed": spaced(one.seed),
                "place": one.place,
                "evolve": one.evolve_chance,
                "seconds": one.grow_seconds,
                "exp": one.base_exp,
            }
            for one in crops
        ],
        "landRanks": [
            {
                "index": one.index,
                "name": spaced(one.name),
                "rank": one.rank_required,
                "value": one.value,
                "text": spaced(one.description),
                "curveMost": one.curve_most,
                "curveHalf": one.curve_half,
                **({"curve": drawn} if (drawn := fitted_curve(one.bonus_curve)) is not None else {}),
            }
            for _key, one in source.repo(FarmingLandRankUpgradeRepo).items()
        ],
        "stickers": [
            {
                "index": one.index,
                "name": spaced(one.name),
                "seed": spaced(one.seed),
                "perSticker": one.value_per_sticker,
                "text": spaced(one.description),
                "image": picture(spaced(one.name)),
                **({"curve": drawn} if (drawn := fitted_curve(one.bonus_curve)) is not None else {}),
            }
            for _key, one in source.repo(FarmingStickerRepo).items()
        ],
        "eventStickers": [
            {
                "name": spaced(one.name),
                "text": spaced(one.description),
                "image": picture(spaced(one.name)),
            }
            for one in source.repo(FarmingEventStickerRepo).as_list
        ],
        "markets": [
            {"name": str(one.name), "text": str(one.bonus).replace("_", " "), "perLevel": one.bonus_per_level,
             "maxLevel": one.max_level, "cost": one.cost, "costExponent": one.cost_exponent, "cropId": one.crop_id,
             "cropIdIncrement": one.crop_id_increment, "cropsFound": one.crop_req,
             "costFormula": market_cost_formula(source, position, float(one.cost), float(one.cost_exponent))}
            for position, one in enumerate(source.repo(FarmingMarketUpgradeRepo).as_list)
        ],
        "exotic": [
            {"index": index, "name": spaced(one.name), "text": spaced(one.bonus), "cropId": one.cost_type,
             "curve": exotic_curve(one.bonus_value, one.diminishing == 1), **cap_fields(caps.of(index))}
            for index, one in enumerate(source.repo(ExoticMarketUpgradeRepo).as_list)
            if spaced(one.name) != spaced(EXOTIC_PLACEHOLDER)
        ],
    }


class Farming(Subject):
    """``Module:Farming/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Farming`` draws them itself."""

    place = Place("Farming")

    seeds = Table("_seeds_rows", key="name", notes=False)
    crops = Table("_crops_rows", key="id", notes=False)
    landRanks = Table("_landRanks_rows", key="name", notes=False)  # noqa: N815 - the module's name for the table
    stickers = Table("_stickers_rows", key="name", notes=False)
    eventStickers = Table("_eventStickers_rows", key="name", notes=False)  # noqa: N815 - the module's name for the table
    markets = Table("_markets_rows", key="name", notes=False)
    exotic = Table("_exotic_rows", key="name", notes=False)

    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")
    organic = Table("_no_rows", key="key", notes=False, values="organic_values")

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        market, column = self._raised
        for at, row in enumerate(found["markets"]):
            if market["adds"] is not None and not _exempt(market, at):
                row["ownMaxLevel"] = row["maxLevel"]
                row["maxLevel"] = row["maxLevel"] + market["adds"]
        for row in found["landRanks"]:
            if (row["index"] + 1) % column["every"] == 0 and column["most"] is not None:
                row["maxLevel"] = column["most"]
        return found

    @functools.cached_property
    def _raised(self) -> tuple[dict[str, Any], dict[str, Any]]:
        return max_level(self.source, MARKET_MAX), max_level(self.source, COLUMN_MAX)

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises the market upgrades' and the fifth land rank column's max level
        (:mod:`core.wiki.max_levels`), with the rows each reaches by name, and the Exotic
        Market's weekly purchases."""
        market, column = self._raised
        markets, ranks = self._found()["markets"], self._found()["landRanks"]
        return {
            "market": {**market, "exemptNames": [str(row["name"]).title() for at, row in enumerate(markets) if _exempt(market, at)]},
            "landRank": {**column, "appliesTo": [row["name"] for row in ranks if "maxLevel" in row]},
            "exoticPurchases": max_level(self.source, EXOTIC_PURCHASES),
        }

    def organic_values(self) -> dict[str, Any]:
        """What an Organic Label multiplies a labelled Exotic Market upgrade's bonus and its
        levels a purchase by; nothing on a build without the labels."""
        found = self.source.repo(OrganicLabelsFacts).row()
        return {"bonus": found.bonus, "levels": found.levels} if found is not None else {}

    def _found(self) -> dict[str, Any]:
        return self._built

    def _seeds_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["seeds"])

    def _crops_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["crops"])

    def _landRanks_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["landRanks"])

    def _stickers_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["stickers"])

    def _eventStickers_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["eventStickers"])

    def _markets_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["markets"])

    def _exotic_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["exotic"])
