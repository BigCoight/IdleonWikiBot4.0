"""Everywhere each item is spent -- the sources table read backwards."""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.models.common.component import Component
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.use_kind import UseKind
from idleonwikibot.models.item.uses import ItemUses, Use
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.item.recipe_repo import RecipeRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.world2.bubble_repo import BubbleRepo
from idleonwikibot.repos.world2.post_office_repo import PostOfficeRepo
from idleonwikibot.repos.world2.vial_repo import VialRepo
from idleonwikibot.repos.world3.building_repo import BuildingRepo
from idleonwikibot.repos.world3.refinery_cost_repo import RefineryCostRepo
from idleonwikibot.repos.world3.salt_lick_repo import SaltLickRepo
from idleonwikibot.repos.world4.chip_repo import ChipRepo
from idleonwikibot.repos.world4.jewel_repo import JewelRepo


class UsesRepo(Repository[ItemUses]):
    """Every item, with every place that asks for it, keyed by internal name.

    The inverse of `SourceRepo`: where that says what gives an item out, this
    says what takes it in. An aggregator, and the only one that adds no
    knowledge: it is a pure inversion of data already exported.

    It exists anyway because the join belongs where it can fail loudly. But it
    carries **references only** -- which repository, which row, how many -- and
    not the rendered names, because a display name copied here is a second copy
    to keep right.

    **Every repository the routes file calls a use is read here**, and only
    those. That file is where the decision lives; a route added without an entry
    there is a route nobody has decided about, and a repository marked a use with
    no route here is a table whose costs are silently missing.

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
    vials: VialRepo
    jewels: JewelRepo
    chips: ChipRepo
    post: PostOfficeRepo
    npcs: NpcRepo
    refinery: RefineryCostRepo
    salt_lick: SaltLickRepo
    buildings: BuildingRepo

    def build(self) -> None:
        found: dict[str, list[Use]] = defaultdict(list)
        self._skipped = 0

        self._recipes(found)
        self._bubbles(found)
        self._vials(found)
        self._jewels(found)
        self._chips(found)
        self._refinery(found)
        self._salt_lick(found)
        self._buildings(found)
        self._post_office(found)
        self._quests(found)

        for item in sorted(found):
            self.add(item, ItemUses(item=item, uses=found[item]))

        if self._skipped:
            self.version.problem(
                f"{self._skipped} ingredient(s) name a meal, liquid, spice or "
                f"quantity of jade rather than an item, so they are not indexed "
                f"here -- their reference is an index into another table, not an "
                f"item id"
            )

    # ------------------------------------------------------------------
    # Routes
    # ------------------------------------------------------------------

    def _recipes(self, found: dict[str, list[Use]]) -> None:
        """Everything an anvil recipe asks for."""
        for recipe in self.recipes.as_list:
            for part in recipe.components:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        kind=UseKind.Recipe,
                        repository="RecipeRepo",
                        key=str(recipe.internal_name),
                        quantity=part.quantity,
                    )
                )

    def _bubbles(self, found: dict[str, list[Use]]) -> None:
        """Everything a bubble is brewed from.

        A negative quantity is the game's way of saying the cost is worked out
        rather than fixed, so it is left absent rather than published as less
        than nothing.
        """
        for bubble in self.bubbles.as_list:
            for part in bubble.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        kind=UseKind.Bubble,
                        repository="BubbleRepo",
                        key=f"{bubble.cauldron}: {bubble.name}",
                        quantity=part.quantity if part.quantity >= 0 else None,
                    )
                )

    def _vials(self, found: dict[str, list[Use]]) -> None:
        """The one item each vial is brewed from."""
        for vial in self.vials.as_list:
            if not str(vial.item):
                continue
            found[str(vial.item)].append(
                Use(kind=UseKind.Vial, repository="VialRepo", key=str(vial.name))
            )

    def _jewels(self, found: dict[str, list[Use]]) -> None:
        """Everything a jewel is set with."""
        for jewel in self.jewels.as_list:
            for part in jewel.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        kind=UseKind.Jewel,
                        repository="JewelRepo",
                        key=str(jewel.name),
                        quantity=part.quantity,
                    )
                )

    def _chips(self, found: dict[str, list[Use]]) -> None:
        """Everything a lab chip is built from."""
        for chip in self.chips.as_list:
            for part in chip.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        kind=UseKind.Chip,
                        repository="ChipRepo",
                        key=str(chip.name),
                        quantity=part.quantity,
                    )
                )

    def _refinery(self, found: dict[str, list[Use]]) -> None:
        """Everything the refinery consumes to make a salt."""
        for salt in self.refinery.as_list:
            for part in salt.cost:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        kind=UseKind.Refinery,
                        repository="RefineryCostRepo",
                        key=str(salt.name),
                        quantity=part.quantity,
                    )
                )

    def _salt_lick(self, found: dict[str, list[Use]]) -> None:
        """The one item each salt-lick upgrade is fed."""
        for lick in self.salt_lick.as_list:
            if not str(lick.item):
                continue
            found[str(lick.item)].append(
                Use(
                    kind=UseKind.SaltLick,
                    repository="SaltLickRepo",
                    key=str(lick.desc),
                    quantity=lick.base_cost,
                )
            )

    def _buildings(self, found: dict[str, list[Use]]) -> None:
        """Everything a town building costs to level."""
        for building in self.buildings.as_list:
            for part in building.level_up_req:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    Use(
                        kind=UseKind.Building,
                        repository="BuildingRepo",
                        key=str(building.name),
                        quantity=part.quantity,
                    )
                )

    def _post_office(self, found: dict[str, list[Use]]) -> None:
        """Everything a post office order asks to be handed in."""
        for box in self.post.as_list:
            for order in box.orders:
                found[str(order.item)].append(
                    Use(
                        kind=UseKind.PostOffice,
                        repository="PostOfficeRepo",
                        key=str(box.name),
                        quantity=order.base,
                    )
                )

    def _quests(self, found: dict[str, list[Use]]) -> None:
        """Everything an NPC wants handed over."""
        for npc in self.npcs.as_list:
            for quest in npc.quests:
                for wanted in quest.item_requirements:
                    found[str(wanted.item)].append(
                        Use(
                            kind=UseKind.Quest,
                            repository="NpcRepo",
                            key=f"{npc.name}: {quest.name or quest.internal_name}",
                            quantity=wanted.quantity,
                        )
                    )

    def _is_item(self, part: Component) -> bool:
        """Whether a component names an item, rather than a slot in some table."""
        if part.kind is ComponentKind.Item and str(part.item):
            return True
        self._skipped += 1
        return False
