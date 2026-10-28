"""The sneaking loot a Sneak Mastery rank adds."""

from __future__ import annotations

from idleonwikibot.facts.world_6.sneaking.sneaking_mastery_loot import (
    SNEAKING_MASTERY_LOOT,
)
from idleonwikibot.models.world_6.sneaking.sneaking_mastery_loot import (
    SneakingMasteryLoot,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.talents.family_bonuses.game_class_repo import GameClassRepo
from idleonwikibot.repos.world_6.sneaking.sneaking_floor_repo import FIRST_LOOT
from idleonwikibot.repos.world_6.sneaking.sneaking_item_repo import SneakingItemRepo


class SneakingMasteryLootRepo(Repository[SneakingMasteryLoot]):
    """`_customblocks.sneaking_mastery_loot`, keyed by item id.

    The loot list ``NinjaInfo[n]`` is floor ``n - 12``, as `SneakingFloorRepo`
    reads it. Items are named through `SneakingItemRepo` and classes through
    `GameClassRepo`; an id or a class either does not hold is reported and kept,
    unnamed.
    """
    place = Place("Sneaking")

    gear: SneakingItemRepo
    classes: GameClassRepo

    def build(self) -> None:
        found = self.fact(SNEAKING_MASTERY_LOOT)
        if found is None:
            return
        items = {
            key: getattr(one.name, "raw", one.name) for key, one in self.gear.items()
        }
        classes = {
            int(one.index): getattr(one.name, "raw", one.name)
            for one in self.classes.as_list
        }
        for one in found.loot or []:
            item, class_type = one.item, one.class_type
            if item not in items:
                self.version.problem(f"{SNEAKING_MASTERY_LOOT.name}: {item} is not in NjEQ")
            if class_type is not None and class_type not in classes:
                self.version.problem(f"{SNEAKING_MASTERY_LOOT.name}: class {class_type} is not in ClassNames")
            try:
                row = SneakingMasteryLoot(
                    rank=one.rank,
                    floor=one.list_ - FIRST_LOOT,
                    item=item,
                    item_name=items.get(item),
                    chance=one.chance,
                    class_type=class_type,
                    class_name=classes.get(class_type)
                    if class_type is not None
                    else None,
                )
            except (ValueError, KeyError) as error:
                self.version.problem(f"{SNEAKING_MASTERY_LOOT.name} {item}: {error}")
                continue
            self.add(item, row)
