"""Everywhere each item is spent -- the sources table read backwards."""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.facts.world_2.alchemy.cauldron_names import (
    CAULDRON_NAMES,
    CauldronNamesRecord,
)
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models.items.use_kind import UseKind
from idleonwikibot.models.items.uses import ItemUsage, ItemUses
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.world_1.anvil.anvil_point_cost_facts import AnvilPointCostFacts
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    VIALS,
    AlchemyBubbleRepo,
    cauldron_names,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_vial_repo import AlchemyVialRepo
from idleonwikibot.repos.world_2.post_office.post_office_order_repo import (
    PostOfficeOrderRepo,
)
from idleonwikibot.repos.world_3.construction.construction_building_repo import (
    ConstructionBuildingRepo,
)
from idleonwikibot.repos.world_3.construction.refinery_cost_repo import RefineryCostRepo
from idleonwikibot.repos.world_3.construction.salt_lick.salt_lick_repo import SaltLickRepo
from idleonwikibot.repos.world_3.worship.prayers.worship_prayer_repo import (
    WorshipPrayerRepo,
)
from idleonwikibot.repos.world_4.laboratory.lab_chips.lab_chip_repo import LabChipRepo
from idleonwikibot.repos.world_4.laboratory.lab_jewels.lab_jewel_repo import LabJewelRepo
from idleonwikibot.repos.world_7.minehead.minehead_glimbo_trade_repo import (
    MineheadGlimboTradeRepo,
)


def _vials_cauldron(drawn: CauldronNamesRecord | None) -> str:
    """What `AlchemyBubbleRepo` calls the vials' group, named as it names every group.

    Read rather than spelled out here: a second spelling kept here is how the skip
    quietly stops skipping when the name changes. `AlchemyBubbleRepo` reports what the
    naming finds wrong, so it is not reported twice.
    """
    names = cauldron_names(drawn.names if drawn is not None else {}, lambda _said: None)
    return names[VIALS] if len(names) > VIALS else ""


class ItemUsageRepo(Repository[ItemUses]):
    """Every item, with every place that asks for it, keyed by internal name.

    The inverse of `ItemSourceRepo`: where that says what gives an item out, this
    says what takes it in. An aggregator, and the only one that adds no
    knowledge: it is a pure inversion of data already exported.

    It exists anyway because the join belongs where it can fail loudly. But it
    carries **references only** -- which repository, which row, how many -- and
    not the rendered names, because a display name copied here is a second copy
    to keep right.

    **Every repository the routes file calls a use is read here**, and only
    those. That file is where the decision lives; a route added without an entry
    there is a route nobody has decided about, and a repository marked a use with
    no route here is a table whose costs are silently missing. `WorshipPrayerRepo` was
    exactly that for as long as both existed: marked `ItemUsage`, read by nothing.

    **A stamp's material is a use this cannot reach.** It is a real cost --
    128 of them, and the wiki lists them by hand -- but it lives on `StampItem`
    inside `SpecificItemRepo`, and the item core may carry no verdict: a verdict
    there would be noise on rows that are all items, and `ItemSourceRepo` called a
    source of its own rows is circular. So the field is unclassifiable where it
    sits, and reading it from here would be mining a repository the routes file
    is not allowed to describe. Moving it wants a decision, not a workaround.

    **Only components that name an item are indexed.** A recipe or a bubble can
    ask for a meal, a liquid, a spice or a quantity of jade, and
    `component_for` strips those to a bare index -- `Meal0` becomes item `0` of
    kind `Meal`. Keying on that would file a use under `"0"`, which is not an
    item id and reads as one. Those are counted and reported instead.
    """

    sections = ()
    place = Place("Items")
    names_from = NameSource.ITEM

    recipes: AnvilRecipeRepo
    bubbles: AlchemyBubbleRepo
    vials: AlchemyVialRepo
    jewels: LabJewelRepo
    chips: LabChipRepo
    post: PostOfficeOrderRepo
    npcs: NpcRepo
    refinery: RefineryCostRepo
    salt_lick: SaltLickRepo
    buildings: ConstructionBuildingRepo
    prayers: WorshipPrayerRepo
    anvil_points: AnvilPointCostFacts
    glimbo: MineheadGlimboTradeRepo

    def build(self) -> None:
        found: dict[str, list[ItemUsage]] = defaultdict(list)
        self._skipped = 0

        self._recipes(found)
        self._bubbles(found)
        self._vials(found)
        self._jewels(found)
        self._chips(found)
        self._refinery(found)
        self._salt_lick(found)
        self._glimbo(found)
        self._buildings(found)
        self._prayers(found)
        self._anvil_points(found)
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

    def _recipes(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything an anvil recipe asks for."""
        for recipe in self.recipes.as_list:
            for part in recipe.components:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    ItemUsage(
                        kind=UseKind.Recipe,
                        repository="AnvilRecipeRepo",
                        key=str(recipe.internal_name),
                        quantity=part.quantity,
                    )
                )

    def _bubbles(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything a bubble is brewed from.

        A negative quantity is the game's way of saying the cost is worked out
        rather than fixed, so it is left absent rather than published as less
        than nothing.

        **The vials are skipped here because `_vials` has them.** The game files
        the vials as a cauldron and `AlchemyBubbleRepo` reads them as one, so walking
        every bubble reaches all 86 of them a second time -- one row saying
        `Vials: SEAWATER` is a bubble and another saying `SEAWATER` is a vial,
        for the same item and the same brew. Every one of the 86 was a
        duplicate.
        """
        skip = _vials_cauldron(self.fact(CAULDRON_NAMES))
        for bubble in self.bubbles.as_list:
            if bubble.cauldron == skip:
                continue
            for part in bubble.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    ItemUsage(
                        kind=UseKind.Bubble,
                        repository="AlchemyBubbleRepo",
                        key=f"{bubble.cauldron}: {bubble.name}",
                        quantity=part.quantity if part.quantity >= 0 else None,
                    )
                )

    def _vials(self, found: dict[str, list[ItemUsage]]) -> None:
        """The one item each vial is brewed from."""
        for vial in self.vials.as_list:
            if not str(vial.item):
                continue
            found[str(vial.item)].append(
                ItemUsage(kind=UseKind.Vial, repository="AlchemyVialRepo", key=str(vial.name))
            )

    def _jewels(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything a jewel is set with."""
        for jewel in self.jewels.as_list:
            for part in jewel.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    ItemUsage(
                        kind=UseKind.Jewel,
                        repository="LabJewelRepo",
                        key=str(jewel.name),
                        quantity=part.quantity,
                    )
                )

    def _chips(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything a lab chip is built from."""
        for chip in self.chips.as_list:
            for part in chip.requirements:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    ItemUsage(
                        kind=UseKind.Chip,
                        repository="LabChipRepo",
                        key=str(chip.name),
                        quantity=part.quantity,
                    )
                )

    def _refinery(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything the refinery consumes to make a salt."""
        for salt in self.refinery.as_list:
            for part in salt.cost:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    ItemUsage(
                        kind=UseKind.Refinery,
                        repository="RefineryCostRepo",
                        key=str(salt.name),
                        quantity=part.quantity,
                    )
                )

    def _salt_lick(self, found: dict[str, list[ItemUsage]]) -> None:
        """The one item each salt-lick upgrade is fed."""
        for lick in self.salt_lick.as_list:
            if not str(lick.item):
                continue
            found[str(lick.item)].append(
                ItemUsage(
                    kind=UseKind.SaltLick,
                    repository="SaltLickRepo",
                    key=str(lick.desc),
                    quantity=lick.base_cost,
                )
            )

    def _glimbo(self, found: dict[str, list[ItemUsage]]) -> None:
        """The item each of Glimbo's trades takes. Its price rises with every
        trade made and has no last trade, so no quantity is given."""
        for trade in self.glimbo.as_list:
            found[str(trade.item)].append(
                ItemUsage(kind=UseKind.Glimbo, repository="MineheadGlimboTradeRepo", key=str(trade.index))
            )

    def _anvil_points(self, found: dict[str, list[ItemUsage]]) -> None:
        """The drop each step of Anvil points is bought with, and the drops the step costs.

        Keyed by the points the step buys, ``1-5``, counting from 1.
        """
        for step in self.anvil_points.as_list:
            if step.last_point is None:
                continue
            found[str(step.item)].append(
                ItemUsage(
                    kind=UseKind.AnvilPoint,
                    repository="AnvilPointCostFacts",
                    key=f"{step.bought_from + 1}-{step.last_point}",
                    quantity=step.total,
                )
            )

    def _prayers(self, found: dict[str, list[ItemUsage]]) -> None:
        """The soul each prayer is bought with.

        **`overrides/names/item_routes.toml` has called `WorshipPrayerRepo` a use all
        along and nothing read it**, which is the failure this class's own
        docstring names: a repository marked a use with no route here is a table
        whose costs are silently missing. The wiki has the rows by hand, in
        `UsedinExtraData`, under `Prayers`.

        No quantity: what a prayer costs grows with its level, so the game gives
        a base and a multiplier rather than a number, and the wiki writes
        `Lots`. An absent quantity says that; a base published as the cost would
        be wrong at every level but the first.
        """
        for prayer in self.prayers.as_list:
            if not str(prayer.soul):
                continue
            found[str(prayer.soul)].append(
                ItemUsage(
                    kind=UseKind.Prayer,
                    repository="WorshipPrayerRepo",
                    key=str(prayer.name),
                )
            )

    def _buildings(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything a town building costs to level."""
        for building in self.buildings.as_list:
            for part in building.level_up_req:
                if not self._is_item(part):
                    continue
                found[str(part.item)].append(
                    ItemUsage(
                        kind=UseKind.Building,
                        repository="ConstructionBuildingRepo",
                        key=str(building.name),
                        quantity=part.quantity,
                    )
                )

    def _post_office(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything a post office order asks to be handed in."""
        for box in self.post.as_list:
            for order in box.orders:
                found[str(order.item)].append(
                    ItemUsage(
                        kind=UseKind.PostOffice,
                        repository="PostOfficeOrderRepo",
                        key=str(box.name),
                        quantity=order.base,
                    )
                )

    def _quests(self, found: dict[str, list[ItemUsage]]) -> None:
        """Everything an NPC wants handed over."""
        for npc in self.npcs.as_list:
            for quest in npc.quests:
                for wanted in quest.item_requirements:
                    found[str(wanted.item)].append(
                        ItemUsage(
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
