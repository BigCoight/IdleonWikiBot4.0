"""Everywhere each item is spent -- the sources table read backwards."""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.models.common.component import Component
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.item.uses import ItemUses, Use
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.item.recipe_repo import RecipeRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.world2.bubble_repo import BubbleRepo
from idleonwikibot.repos.world2.post_office_repo import PostOfficeRepo
from idleonwikibot.repos.world4.jewel_repo import JewelRepo


class UsesRepo(Repository[ItemUses]):
    """Every item, with every place that asks for it, keyed by internal name.

    The inverse of `SourceRepo`: where that says what gives an item out, this
    says what takes it in. A fourth aggregator, which decision 56 does not name
    because 3.0's version added no knowledge -- it is a pure inversion of data
    already exported.

    It is ported anyway for decision 56's reason: the join belongs where it can
    fail loudly. But it carries **references only** -- which repository, which
    row, how many -- and not the rendered names 3.0 stored beside them, because
    a display name copied here is a second copy to keep right.

    **Only components that name an item are indexed.** A recipe or a bubble can
    ask for a meal, a liquid, a spice or a quantity of jade, and
    `component_for` strips those to a bare index -- `Meal0` becomes item `0` of
    kind `Meal`. Keying on that would file a use under `"0"`, which is not an
    item id and reads as one. Those are counted and reported instead.
    """

    sections = ()
    category = "Item"
    names_from = NameSource.ITEM

    recipes: RecipeRepo
    bubbles: BubbleRepo
    jewels: JewelRepo
    post: PostOfficeRepo
    npcs: NpcRepo

    def build(self) -> None:
        found: dict[str, list[Use]] = defaultdict(list)
        self._skipped = 0

        for recipe in self.recipes.as_list:
            for part in recipe.components:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        repository="RecipeRepo",
                        key=str(recipe.internal_name),
                        quantity=part.quantity,
                    )
                )
        for bubble in self.bubbles.as_list:
            for part in bubble.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        repository="BubbleRepo",
                        key=f"{bubble.cauldron}: {bubble.name}",
                        quantity=part.quantity if part.quantity >= 0 else None,
                    )
                )
        for jewel in self.jewels.as_list:
            for part in jewel.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        repository="JewelRepo",
                        key=str(jewel.name),
                        quantity=part.quantity,
                    )
                )
        for box in self.post.as_list:
            for order in box.orders:
                found[str(order.item)].append(
                    Use(
                        repository="PostOfficeRepo",
                        key=str(box.name),
                        quantity=order.base,
                    )
                )
        for npc in self.npcs.as_list:
            for quest in npc.quests:
                for wanted in quest.item_requirements:
                    found[str(wanted.item)].append(
                        Use(
                            repository="NpcRepo",
                            key=f"{npc.name}: {quest.name or quest.internal_name}",
                            quantity=wanted.quantity,
                        )
                    )

        for item in sorted(found):
            self.add(item, ItemUses(item=item, uses=found[item]))

        if self._skipped:
            self.version.problem(
                f"{self._skipped} ingredient(s) name a meal, liquid, spice or "
                f"quantity of jade rather than an item, so they are not indexed "
                f"here -- their reference is an index into another table, not an "
                f"item id"
            )

    def _is_item(self, part: Component) -> bool:
        """Whether a component names an item, rather than a slot in some table."""
        if part.kind is ComponentKind.Item and str(part.item):
            return True
        self._skipped += 1
        return False
