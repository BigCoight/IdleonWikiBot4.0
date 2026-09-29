"""The sneaking loot a Sneak Mastery rank adds."""

from __future__ import annotations

from idleonwikibot.models.world6.sneaking_mastery_loot import SneakingMasteryLoot
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.game_class_repo import GameClassRepo
from idleonwikibot.repos.world6.sneaking_floor_repo import FIRST_LOOT
from idleonwikibot.repos.world6.sneaking_item_repo import SneakingItemRepo

#: The record the facts pass writes the loot under.
FACT = "sneaking_mastery_loot"


class SneakingMasteryLootRepo(Repository[SneakingMasteryLoot]):
    """`_customblocks.sneaking_mastery_loot`, keyed by item id.

    The loot list ``NinjaInfo[n]`` is floor ``n - 12``, as `SneakingFloorRepo`
    reads it. Items are named through `SneakingItemRepo` and classes through
    `GameClassRepo`; an id or a class either does not hold is reported and kept,
    unnamed.
    """

    sections = (FACTS,)
    category = "Worlds/6"

    gear: SneakingItemRepo
    classes: GameClassRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        items = {
            key: getattr(one.name, "raw", one.name) for key, one in self.gear.items()
        }
        classes = {
            int(one.index): getattr(one.name, "raw", one.name)
            for one in self.classes.as_list
        }
        for one in found.get("loot") or []:
            item, class_type = one["item"], one.get("class_type")
            if item not in items:
                self.version.problem(f"{FACT}: {item} is not in NjEQ")
            if class_type is not None and class_type not in classes:
                self.version.problem(f"{FACT}: class {class_type} is not in ClassNames")
            try:
                row = SneakingMasteryLoot(
                    rank=one["rank"],
                    floor=one["list"] - FIRST_LOOT,
                    item=item,
                    item_name=items.get(item),
                    chance=one["chance"],
                    class_type=class_type,
                    class_name=classes.get(class_type)
                    if class_type is not None
                    else None,
                )
            except (ValueError, KeyError) as error:
                self.version.problem(f"{FACT} {item}: {error}")
                continue
            self.add(item, row)
