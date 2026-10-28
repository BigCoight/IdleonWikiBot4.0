"""FlurboShop, with the shop's line for an item it will not sell yet."""

from __future__ import annotations

from idleonwikibot.facts.world_1.dungeons.flurbo_shop.flurbo_shop_locks import (
    FLURBO_SHOP_LOCKS,
    ArmRow,
)
from idleonwikibot.models.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop import (
    DungeonFlurboShop,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DungeonFlurboShopRepo(Repository[DungeonFlurboShop]):
    """`DungFlurboShop`, keyed by the item's id.

    An item sold only after the one before it (column 2 is 1) takes, from the
    game's code, the line the shop draws for it until then: the arm of the
    chain on its row, with a level that grows with the row filled in. A build
    extracted before the fact existed leaves it None.
    """

    sections = ("DungFlurboShop",)
    place = Place("Dungeons", "Flurbo Shop")
    facts_optional = True

    def build(self) -> None:
        locks = self.fact(FLURBO_SHOP_LOCKS)
        for index, raw in enumerate(self.section()):
            try:
                row = DungeonFlurboShop.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DungFlurboShop row {index}: {error}")
                continue
            if locks is not None and int(row.no_purchases) == 1:
                row = row.model_copy(update={"lock": _lock(locks.arms, index)})
            self.add(str(row.int_id), row)


def _lock(arms: list[ArmRow], row: int) -> str:
    """The line of the first arm whose threshold is above ``row`` (the last arm past them all)."""
    arm = next((one for one in arms if one["below"] is None or row < int(str(one["below"]))), arms[-1])
    level = arm["level"]
    if not isinstance(level, dict):
        return str(arm["text"])
    return f"{arm['text']}{level['base'] + level['step'] * (row - level['from'])}{arm['after']}"
