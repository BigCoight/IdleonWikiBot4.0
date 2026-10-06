"""``Module:RoyalGuardian/data.json``: the Royal Statues, the Orblet Shop, Statue Flairs and outposts.

Four tables from the Royal Guardian's repositories:

- **statues**: `RoyalStatueRepo`, the game's placeholders left out (a statue
  whose text is a bare number is one the game has not written). The game's
  text keeps its marks: ``}`` is the statue's multiplier, ``1 + bonus/100``
  with the bonus growing from level 1, published as its curve in the level.
- **orblets**: `OrbletMarketUpgradeRepo` with its prices (`OrbletMarketPriceRepo`)
  and, on Glorification's row, what a purchase takes and the texts the shop
  shows in its place (`OrbletGlorificationRepo`). ``costFormula`` is the
  price at level ``L`` in the calculator gadget's language, checked against
  every price the game's rule gives before it is published.
- **flairs**: `StatueFlairRepo`, named by the statue's item; a statue whose
  marble drops nowhere the kingdom reaches is left out.
- **outposts**: `RoyalOutpostRepo`, with each map's name and world from
  `MapRepo`; a map in a world the kingdom does not reach, or whose name the
  game has not written (a placeholder), is left out.

The keys the unconverted ``Module:RoyalGuardian`` reads are published beside
the declared tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import at, floored_below, number
from idleonwikibot.core.wiki.curves import curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.item.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.item.statue_repo import StatueRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.overrides import is_placeholder
from idleonwikibot.repos.world7.orblet_glorification_repo import OrbletGlorificationRepo
from idleonwikibot.repos.world7.orblet_market_price_repo import OrbletMarketPriceRepo
from idleonwikibot.repos.world7.orblet_market_upgrade_repo import OrbletMarketUpgradeRepo
from idleonwikibot.repos.world7.royal_outpost_repo import RoyalOutpostRepo
from idleonwikibot.repos.world7.royal_statue_repo import RoyalStatueRepo

#: Where the Orblet Shop's rule stops flooring its price.
FLOORED_BELOW = 1e6


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _statues(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "index": one.index,
            "name": one.name,
            "text": said(one.description),
            "curve": _multiplier(float(one.base_bonus), float(one.bonus_per_level)),
            "restoreItem": source.item_name(one.restore_item),
            "restoreChance": one.restore_chance,
            "enchantItem": source.item_name(one.enchant_item),
            "enchantChance": one.enchant_chance,
            "enchantRule": one.enchant_rule,
            "itemsPerTry": one.items_per_try,
        }
        for one in source.repo(RoyalStatueRepo).as_list
        if not one.placeholder
    ]


def _multiplier(base: float, per: float) -> dict[str, Any]:
    """The statue's ``}``, ``1 + (base + per · (level − 1)) / 100``, as a curve in the level."""
    return curve("add", per=round(per / 100, 10), base=round(1 + (base - per) / 100, 10))


def _cost_formula(base: float, scale: float, prices: list[float]) -> str:
    """``L + base × scale^L``, floored below a million, checked against the game's prices.

    Raises:
        ValueError: If the formula misses a price the game's rule gives.
    """
    formula = floored_below(f"L + {number(base)} * pow({number(scale)}, L)", FLOORED_BELOW)
    for level, price in enumerate(prices):
        if abs(at(formula, level) - float(price)) > 1e-6 * max(1.0, abs(float(price))):
            raise ValueError(f"the price formula gives {at(formula, level)} at level {level}; the game {price}")
    return formula


def _orblets(source: Source) -> list[dict[str, Any]]:
    prices = source.repo(OrbletMarketPriceRepo).by_key
    glory = {one.position: one for one in source.repo(OrbletGlorificationRepo).as_list}
    out = []
    for position, one in enumerate(source.repo(OrbletMarketUpgradeRepo).as_list):
        priced = prices.get(str(one.name))
        levels = [float(price) for price in priced.prices] if priced else []
        row: dict[str, Any] = {
            "name": said(one.name),
            "text": said(one.description),
            "perLevel": one.bonus_per_level,
            "maxLevel": one.max_level,
            "firstCost": levels[0] if levels else None,
            "costToMax": sum(levels) if levels else None,
            "costFormula": _cost_formula(float(one.base_cost), float(one.cost_scaling), levels) if levels else None,
        }
        glorified = glory.get(position)
        if glorified is not None:
            row.update({
                "glorification": {
                    "price": glorified.price,
                    "shownPrice": glorified.shown_price,
                    "chance": glorified.chance,
                    "offer": said(glorified.offer),
                    "glorified": said(glorified.glorified),
                    "noOutpost": said(glorified.no_outpost),
                },
                "firstCost": None, "costToMax": None, "costFormula": None,
            })
        out.append(row)
    return out


def _flairs(source: Source) -> dict[str, Any]:
    flairs = [one for one in source.repo(StatueFlairRepo).as_list if one.obtainable]
    statues = _statue_items(source)
    return {
        "unlockedBy": flairs[0].unlocked_by if flairs else None,
        "multis": [tier.exp_multi for tier in flairs[0].tiers] if flairs else [],
        "rows": [
            {
                "statue": statues.get(one.statue, f"Statue {one.statue + 1}"),
                "marble": source.item_name(one.marble),
                "costs": [tier.cost for tier in one.tiers],
            }
            for one in flairs
        ],
    }


def _statue_items(source: Source) -> dict[int, str]:
    """Each statue's item name, by the statue's number: the item that carries that statue's row."""
    numbers = {one.model_dump_json(): at for at, one in enumerate(source.repo(StatueRepo).as_list)}
    found: dict[int, str] = {}
    for key, one in source.repo(ItemRepo).items():
        statue = getattr(one.specific, "statue_data", None)
        if statue is not None and statue.model_dump_json() in numbers:
            found.setdefault(numbers[statue.model_dump_json()], source.item_name(key))
    return found


def _outposts(source: Source) -> list[dict[str, Any]]:
    maps = {int(one.id): one for one in source.repo(MapRepo).as_list}
    out = []
    for one in source.repo(RoyalOutpostRepo).as_list:
        place = maps.get(one.map_id)
        if not one.world_reached or (place is not None and is_placeholder(str(place.name))):
            continue
        out.append({
            "map": said(place.name) if place and str(place.name) else one.map,
            "world": place.world if place else None,
            "kills": one.kills,
        })
    return out


class RoyalGuardian(Subject):
    """The Royal Guardian's statues, shop, flairs and outposts."""

    # A statue's } is 1 + bonus / 100, the bonus growing from level 1.
    statues = Table(
        "statue_rows", key="number", caption="Royal Statues", notes=False,
        columns=[
            col.plain("Statue", "shown_name", id="name"),
            col.text("Bonus", "text", id="bonus", screen="Royal Statues", fill={"}": col.per_level(field="curve")}),
            col.item("Restore Item", "restore_item", id="restore", quantity=col.amount(field="per_try")),
            col.chance("Restore Chance", "restore_chance", id="restoreChance"),
            col.item("Enchant Item", "enchant_item", id="enchant", quantity=col.amount(field="per_try")),
            col.chance("Enchant Chance", "enchant_chance", id="enchantChance", chip="big", then=[
                col.plain(field="enchant_line", before=" at level 1<br><small>At level L: ", after="</small>")]),
        ],
    )
    # Glorification's row: what every purchase takes, and the three texts the shop
    # shows in place of its description.
    orblets = Table(
        "orblet_rows", key="position", caption="Orblet Shop", max_level="level_box", notes=False,
        columns=[
            col.name("Upgrade", "name"),
            col.choose("Bonus", by=Field("kind"), id="bonus", kinds={
                "upgrade": col.text(field="text", fill={
                    "{": col.per_level(field="per_level"), "}": col.per_level(field="per_level", form="multi")}),
                "glory": col.plain(field="offer", under=[
                    col.plain(field="glorified", before="Once glorified: "),
                    col.plain(field="no_outpost", before="On a map with no outpost: ")]),
            }),
            col.amount("Max Lv", "max_level", id="max", empty="&mdash;"),
            col.choose("Cost", by=Field("kind"), id="cost", kinds={
                "upgrade": col.costs(formula="cost_formula", max="max_level", unit=" Orblets",
                                     today=col.amount(field="cost_to_max", empty="&mdash;")),
                "glory": col.number(field="price", commas=True, after="x {{ItemDisplay|Orblet}} each purchase",
                                    under=[col.plain(field="price_note", small=True)]),
            }),
        ],
    )
    # A grid of costs compared down its columns: a table, not cards.
    flairs = Table(
        "flair_rows", key="position", caption="Statue Flairs", form="table", sortable=True, notes=False,
        intro="flair_intro",
        columns=[
            col.item("Statue", "statue"),
            col.item("Marble", "marble"),
            col.spread("costs", heads=lambda rows: rows[0]["tier_heads"] if rows else [], id="tier",
                       each=col.number(field="cost", commas=True)),
        ],
    )
    outposts = Table(
        "outpost_rows", key="position", caption="Outposts", form="table", sortable=True, collapsible=True,
        notes=False,
        columns=[
            col.plain("World", "world", empty="&mdash;"),
            col.area("Map", "map"),
            col.amount("Kills to Clear", "kills"),
        ],
    )

    def statue_rows(self) -> list[dict[str, Any]]:
        return [
            {"number": str(int(one["index"]) + 1), "shown_name": one["name"] or f"Royal Statue {int(one['index']) + 1}",
             "text": one["text"], "curve": one["curve"], "restore_item": one["restoreItem"],
             "restore_chance": one["restoreChance"], "enchant_item": one["enchantItem"],
             "enchant_chance": one["enchantChance"], "per_try": one["itemsPerTry"],
             "enchant_line": f"{one['enchantRule']}, n = {int(one['index'])}"}
            for one in _statues(self.source)
        ]

    def orblet_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _orblets(self.source):
            glory = one.get("glorification")
            row = {"name": one["name"], "kind": "glory" if glory else "upgrade", "text": one["text"],
                   "per_level": one["perLevel"], "max_level": None if glory else one["maxLevel"],
                   "level_box": None if glory else one["maxLevel"], "cost_formula": one["costFormula"],
                   "cost_to_max": one["costToMax"], "offer": None, "glorified": None, "no_outpost": None,
                   "price": None, "price_note": None}
            if glory:
                row |= {"offer": glory["offer"], "glorified": glory["glorified"], "no_outpost": glory["noOutpost"],
                        "price": glory["price"],
                        "price_note": f"The shop shows {float(glory['shownPrice']):,.0f} before the first; every "
                                      f"purchase takes {float(glory['price']):,.0f}."}
            out.append(row)
        return out

    def flair_rows(self) -> list[dict[str, Any]]:
        flairs = _flairs(self.source)
        heads = [f"Tier {tier} ({float(multi):g}x)" for tier, multi in enumerate(flairs["multis"], 1)]
        return [one | {"tier_heads": heads, "costs": [{"cost": cost} for cost in one["costs"]]}
                for one in flairs["rows"]]

    def flair_intro(self, _rows: object) -> str:
        unlocked = _flairs(self.source)["unlockedBy"]
        return (f"Unlocked by the Royal Armory's '''{unlocked}''' upgrade. Each tier is bought with the statue's "
                "marble, and multiplies the statue EXP of each statue of its kind deposited by the figure in its "
                "heading.")

    def outpost_rows(self) -> list[dict[str, Any]]:
        return _outposts(self.source)

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:RoyalGuardian`` reads until its tables are drawn from ``_tables``."""
        source = self.source
        return {"statues": _statues(source), "orblets": _orblets(source), "flairs": _flairs(source),
                "outposts": _outposts(source)}
