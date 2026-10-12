"""``Module:RoyalArmory/data.json``: the Royal Armory's upgrades, their prices and filled texts."""

from __future__ import annotations

import functools
from fractions import Fraction
from typing import Any

from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world7.armory_fills import ARMORY_FILLS, MARBLE_DROPS
from idleonwikibot.models.misc.tiered_upgrade import ArmoryUpgrade
from idleonwikibot.models.world7.armory_fills import ArmoryFills
from idleonwikibot.models.world7.outpost_command_rank import OutpostCommandRank
from idleonwikibot.repos.item.statue_flair_repo import StatueFlairRepo
from idleonwikibot.repos.misc.upgrades.armory_upgrade_repo import ArmoryUpgradeRepo
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world7.outpost_command_rank_facts import OutpostCommandRankFacts
from idleonwikibot.subjects.royal_armory.fills import Shelves, filled
from idleonwikibot.subjects.shared import geometric, name_key, price

#: The smallest max level the levelled-upgrade tables write for "no limit". The
#: developer's notes: `Max LV (99999 = infinite)`; the Armory writes 999999.
ARMORY_NO_LIMIT = 99999


#: `ArmoryUpgCost`'s factor for the shelf an upgrade is on: 25 * 1.24**k * (3 + 5k).
_ARMORY_SHELF_STEP = Fraction(124, 100)


#: The two upgrades `ArmoryUpgCost` prices flat for their first levels, by row:
#: (levels priced flat, the flat price).
_ARMORY_FLAT = {46: (3, 2), 58: (1, 3)}


def _armory_costs(
    one: ArmoryUpgrade, row: int, most: int | None
) -> tuple[str | None, str | None]:
    """What the first level and every level cost, before discounts read from a save.

    From the game's ``ArmoryUpgCost``: the shelf's factor times the base cost
    times the scaling to the power of the level, with two upgrades priced flat
    for their first levels. Left out: the masterclass cost reduction and the
    Jelly bonuses on the first five and ten shelves, which read a save.

    None for an upgrade on no shelf, which the game never prices; the second is
    None where the upgrade has no limit.
    """
    if one.shelf is None:
        return None, None
    shelf = int(one.shelf)
    step = (
        25 * _ARMORY_SHELF_STEP**shelf * (3 + 5 * shelf)
        * Fraction(str(float(one.base_cost)))
    )
    scaling = Fraction(str(float(one.cost_scaling)))
    flat_levels, flat_price = _ARMORY_FLAT.get(row, (0, 0))
    first = Fraction(flat_price) if flat_levels else step
    if most is None:
        return price(first), None
    flat = min(flat_levels, most)
    total = flat * flat_price + geometric(
        step * scaling**flat, scaling, most - flat
    )
    return price(first), price(total)


def _armory_cost_formula(one: ArmoryUpgrade, row: int) -> str | None:
    """The cost of the next level at level ``L``, before discounts, as a formula in the
    calculator gadget's language: :func:`_armory_costs`' rule level by level, the
    flat price for the levels it covers. None for an upgrade on no shelf."""
    if one.shelf is None:
        return None
    shelf = int(one.shelf)
    step = 25 * float(_ARMORY_SHELF_STEP) ** shelf * (3 + 5 * shelf) * float(one.base_cost)
    rule = f"{number(step)} * pow({number(float(one.cost_scaling))}, L)"
    flat_levels, flat_price = _ARMORY_FLAT.get(row, (0, 0))
    if flat_levels:
        rule = f"ifless(L, {number(flat_levels)}, {number(flat_price)}, {rule})"
    return check(rule)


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

    ``bonus`` is ``description`` with the game's marks filled, ``explain`` the
    lines saying what a filled value follows, and ``units`` Kingdom
    Sovereignty's recruits by level (see :mod:`.fills`). All three are absent
    on a build extracted before the Armory's fills were read. ``commandRanks``,
    on the Command Rank upgrade only, is the unit each rank adds, over two turns
    of the order, with the order's length and a glorified outpost's extra unit.
    """
    upgrades = source.repo(ArmoryUpgradeRepo).as_list
    fills = source.repo(published(ARMORY_FILLS)).row()
    ranks = source.repo(OutpostCommandRankFacts).as_list
    shelves = Shelves([one for one in upgrades if isinstance(one, ArmoryUpgrade)])
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(upgrades):
        assert isinstance(one, ArmoryUpgrade)
        name = str(one.name)
        most = int(one.max_level)
        first, total = _armory_costs(
            one, at, None if most >= ARMORY_NO_LIMIT else most
        )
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
                "costFormula": _armory_cost_formula(one, at),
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
MARBLE_ROW = 41


def _marbles(source: Source, fills: ArmoryFills | None) -> dict[str, Any]:
    """Each marble the kingdom's maps drop, its world and its base chance, and
    the early boost, for the Royal Marble card; nothing on a build without them."""
    drops = source.repo(published(MARBLE_DROPS)).row()
    if fills is None or drops is None:
        return {}
    reached = {one.marble for one in source.repo(StatueFlairRepo).as_list if one.obtainable}
    rows = []
    for world in range(len(reached) + 10):
        item = f"{drops.item_stem}{world}"
        if item in reached:
            rows.append({"marble": source.item_name(item), "world": world + 1,
                         "chance": 1 / (float(fills.marble_base) + float(fills.marble_growth) * world ** 2)})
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

    upgrades = Table("_upgrades_rows", key="name", notes=False)

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])
