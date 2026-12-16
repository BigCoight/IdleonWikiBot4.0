"""``Module:RoyalArmory/data.json``: the Royal Armory's upgrades, their prices and filled texts."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from typing import Any

from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.effect_notes import armory_notes
from idleonwikibot.core.wiki.numbers import price
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.facts.world_6.royal_armory.armory_cost_rule import ARMORY_COST
from idleonwikibot.models._core.tiered_upgrade import ArmoryUpgrade
from idleonwikibot.models.world_6.royal_armory.armory_fills import ArmoryFills
from idleonwikibot.models.world_6.royal_armory.outpost_command_rank import (
    OutpostCommandRank,
)
from idleonwikibot.overrides.constants import pending
from idleonwikibot.overrides.constants.world_6.royal_armory import ARMORY_NO_LIMIT
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.statues.statue import Statue
from idleonwikibot.repos.world_1.statues.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.world_6.royal_armory.armory_fills_facts import ArmoryFillsFacts
from idleonwikibot.repos.world_6.royal_armory.armory_upgrade_repo import ArmoryUpgradeRepo
from idleonwikibot.repos.world_6.royal_armory.marble_drops_facts import MarbleDropsFacts
from idleonwikibot.repos.world_6.royal_armory.outpost_command_rank_facts import (
    OutpostCommandRankFacts,
)
from idleonwikibot.repos.world_6.royal_armory.royal_armory_rules import RoyalArmoryRules
from idleonwikibot.subjects.world_6.royal_armory.fills import Shelves, filled

#: The smallest max level the levelled-upgrade tables write for "no limit". The
#: developer's notes: `Max LV (99999 = infinite)`; the Armory writes 999999.


#: ``ArmoryUpgCost``, read with an upgrade's level as ``L``: the upgrade on shelf
#: place ``t`` is row ``Research[43][t]``.
COST = CostRead(ARMORY_COST, "ArmoryUpgCost", "RoyalG[2][Math.round(CustomLists.h.Research[43][t])]")

#: The discounts ``ArmoryUpgCost`` reads, at none: the masterclass reduction and
#: the Jelly bonuses on the first five and ten shelves.
NO_DISCOUNTS: dict[str, object] = {
    'Summoning("AllMasterclassCostRedux",0,0)': 1,
    'JellyOperation("RoG_BonusQTY",11,0)': 0,
    'JellyOperation("RoG_BonusQTY",26,0)': 0,
}


def _armory_cost(source: Source, shelves: list[str], one: ArmoryUpgrade, row: int, most: int | None) -> RuleCost:
    """What the upgrade in ``row`` costs by level, before discounts read from a save.

    Every other upgrade is held at level 0: the rule prices two upgrades flat
    for their first levels by their own level.
    """
    assert one.shelf is not None
    upgrades = {row: {1: float(one.base_cost), 2: float(one.cost_scaling)}}
    lists = {"h": {"Research": {43: shelves}, "ArmoryUpg": upgrades}}
    bindings = {**NO_DISCOUNTS, "RoyalG": {2: defaultdict(int)}, "CustomLists": lists}
    return COST.price(source, [int(one.shelf), 0], bindings, most)


def _armory_costs(cost: RuleCost | None, most: int | None) -> tuple[str | None, str | None]:
    """What the first level and every level cost: None for an upgrade on no shelf,
    which the game never prices; the second None where the upgrade has no limit."""
    if cost is None:
        return None, None
    first = price(Fraction(cost.at(0)))
    return first, None if most is None else price(Fraction(cost.total(0, most)))


def royal_armory_rows(source: Source) -> list[dict[str, Any]]:
    """Every upgrade the Armory holds: the 69 on shelves in shelf order, then the rest.

    ``shelf`` counts from 1, as the game's own *"Shelf #N"* does, and is None
    for an upgrade on no shelf. ``resource`` and ``requires`` are that shelf's:
    what it is paid in and the total upgrades at which it opens. A shelf past
    the last upgrade carries a requirement of 8800, and none is published.

    ``baseCost`` and ``costScaling`` are the table's own columns. ``firstCost``
    and ``costToMax`` are the game's prices from them, before discounts read
    from a save (see :func:`_armory_costs`), and ``costFormula`` the price of the
    next level at level ``L`` in the calculator gadget's language.

    ``maxLevel`` is the game's own number, 999999 included; such a row has no
    ``costToMax``.

    ``effectNote`` is the generated note where the code never applies the
    upgrade as its text says (:func:`core.wiki.effect_notes.armory_notes`), else None.

    ``bonus`` is ``description`` with the game's marks filled, ``explain`` the
    lines saying what a filled value follows, and ``units`` Kingdom
    Sovereignty's recruits by level (see :mod:`.fills`). All three are absent
    on a build extracted before the Armory's fills were read. ``commandRanks``,
    on the Command Rank upgrade only, is the unit each rank adds, over two turns
    of the order, with the order's length and a glorified outpost's extra unit.
    """
    upgrades = source.repo(ArmoryUpgradeRepo).as_list
    fills = source.repo(RoyalArmoryRules).only(ArmoryFillsFacts)
    ranks = source.repo(OutpostCommandRankFacts).as_list
    shelves = Shelves([one for one in upgrades if isinstance(one, ArmoryUpgrade)])
    notes = armory_notes(upgrades)
    rows: list[dict[str, Any]] = []
    # `Research[43]`: the row on each shelf place, as the game lists it.
    placed = {int(one.shelf): at for at, one in enumerate(upgrades)
              if isinstance(one, ArmoryUpgrade) and one.shelf is not None}
    shelf_rows = [str(placed[place]) for place in sorted(placed)]
    for at, one in enumerate(upgrades):
        assert isinstance(one, ArmoryUpgrade)
        name = str(one.name)
        most = int(one.max_level)
        limit = None if most >= ARMORY_NO_LIMIT else most
        cost = _armory_cost(source, shelf_rows, one, at, limit) if one.shelf is not None else None
        first, total = _armory_costs(cost, limit)
        rows.append(
            {
                "shelf": one.shelf + 1 if one.shelf is not None else None,
                "row": at,
                "name": name,
                "nameKey": name_key(name),
                "description": str(one.description),
                "resource": one.shelf_cost_type,
                "requires": one.shelf_requires,
                "baseCost": whole(one.base_cost),
                "costScaling": whole(one.cost_scaling),
                "bonusPerLevel": whole(one.value),
                "maxLevel": most,
                "firstCost": first,
                "costToMax": total,
                "costFormula": cost.formula if cost is not None else None,
                "effectNote": notes[at],
                **_filled(fills, shelves, at),
                **_command_ranks(ranks, at),
                **(_marbles(source, fills) if at == MARBLE_ROW else {}),
            }
        )
    rows.sort(
        key=lambda row: (row["shelf"] is None, row["shelf"] or 0, row["row"])
    )
    return rows


def _filled(fills: ArmoryFills | None, shelves: Shelves, row: int) -> dict[str, Any]:
    """The row's filled text fields, leaving out what is empty."""
    if fills is None:
        return {}
    got = filled(fills, shelves, row)
    out: dict[str, Any] = {"bonus": got.bonus}
    if got.explain:
        out["explain"] = got.explain
    if got.units:
        out["units"] = got.units
    return out


#: The upgrade ``MarbleDrop`` reads (``ArmoryUpgBonus`` 41): Royal Marble's row.
MARBLE_ROW = pending(41)


def _marbles(source: Source, fills: ArmoryFills | None) -> dict[str, Any]:
    """Each marble the kingdom's maps drop, its world and its base chance, and
    the early boost, for the Royal Marble card; nothing on a build without them."""
    drops = source.repo(RoyalArmoryRules).only(MarbleDropsFacts)
    if fills is None or drops is None:
        return {}
    statues = source.repo(Statue)
    reached = {
        flair.marble for one in statues.as_list
        if (flair := statues.part(one, StatueFlairRepo)) is not None and flair.obtainable
    }
    rows = []
    for world in range(len(reached) + 10):
        item = f"{drops.item_stem}{world}"
        if item in reached:
            rows.append({"marble": source.item_name(item), "world": world + 1,
                         "chance": float(drops.scale)
                                   / (float(fills.marble_base) + float(fills.marble_growth) * world ** 2)})
    early = int(float(drops.early))
    return {"marbles": rows, "marbleNote": f"The first marble found is {early}x as likely, each one after "
                                            f"1x less, until the {early - 1}th."}


def _command_ranks(ranks: list[OutpostCommandRank], row: int) -> dict[str, Any]:
    """The unit each Command Rank adds, on the upgrade whose panel names them; nothing elsewhere."""
    mine = [one for one in ranks if one.upgrade == row]
    if not mine:
        return {}
    return {"commandRanks": {
        "ranks": [{"rank": one.rank, "adds": one.adds} for one in mine],
        "cycle": mine[0].cycle,
        "glorifiedAdds": mine[0].glorified_adds,
    }}


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The Royal Armory's upgrades and the shelves they sit on."""
    rows = royal_armory_rows(source)
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "upgrades": len(rows),
            "shelves": sum(1 for row in rows if row["shelf"] is not None),
        },
        "upgrades": rows,
    }


class RoyalArmory(Subject):
    """``Module:RoyalArmory/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:RoyalArmory`` draws them itself."""

    place = Place("Royal Armory")

    upgrades = Table("_upgrades_rows", key="name", notes=False)

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])
