"""Every item, as the specific kind of thing it actually is."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models.enums.type_gen import TypeGen
from idleonwikibot.models.item.definition import ItemDefinition
from idleonwikibot.models.item.specific.armour_item import ArmourItem
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.card_item import CardItem
from idleonwikibot.models.item.specific.carry_bag_item import CarryBagItem
from idleonwikibot.models.item.specific.chest_item import ChestItem
from idleonwikibot.models.item.specific.desc_item import DescItem
from idleonwikibot.models.item.specific.fishing_toolkit_item import FishingToolkitItem
from idleonwikibot.models.item.specific.food_item import FoodItem
from idleonwikibot.models.item.specific.golden_food_item import GoldenFoodItem
from idleonwikibot.models.item.specific.inv_bag_item import InvBagItem
from idleonwikibot.models.item.specific.keychain_item import KeychainItem
from idleonwikibot.models.item.specific.obol_item import ObolItem
from idleonwikibot.models.item.specific.ore_item import OreItem
from idleonwikibot.models.item.specific.skull_item import SkullItem
from idleonwikibot.models.item.specific.stamp_item import StampItem
from idleonwikibot.models.item.specific.statue_item import StatueItem
from idleonwikibot.models.item.specific.stone_item import StoneItem
from idleonwikibot.models.item.specific.tool_item import ToolItem
from idleonwikibot.models.item.specific.trap_box_item import TrapBoxItem
from idleonwikibot.models.item.specific.weapon_item import WeaponItem
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.card.card_repo import UNNAMED_CARD, CardRepo
from idleonwikibot.repos.dungeons.keychain_bonus_repo import KeychainBonusRepo
from idleonwikibot.repos.item.card_drop_chance_repo import CardDropChanceRepo
from idleonwikibot.repos.item.fishing_toolkit_repo import FishingToolkitRepo
from idleonwikibot.repos.item.item_detail_repo import ITEM_SECTION_PREFIX, ItemDetailRepo
from idleonwikibot.repos.item.stamp_description_repo import StampDescriptionRepo
from idleonwikibot.repos.item.statue_repo import StatueRepo
from idleonwikibot.repos.item.storage_order_repo import StorageOrderRepo
from idleonwikibot.repos.item.trap_box_repo import TrapBoxRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.overrides import display_names

#: What the game calls a food that is golden. The two are the same ``typeGen``
#: and differ only by this label.
GOLDEN_FOOD = "Golden Food"

#: Types that are a name, a price and something written on them. The largest
#: group by far, and the reason `DescItem` exists.
DESCRIBED: tuple[TypeGen, ...] = (
    TypeGen.dFish,
    TypeGen.dBugs,
    TypeGen.dCritters,
    TypeGen.dSouls,
    TypeGen.bCraft,
    TypeGen.dQuest,
    TypeGen.dCardPack,
    TypeGen.dTimeCandy,
    TypeGen.dCurrency,
)

#: Raw materials, which carry no second block at all -- 36 items in 1.19.
BARE: tuple[TypeGen, ...] = (TypeGen.bLog, TypeGen.bLeaf, TypeGen.bBar)

#: Everything worn. Cosmetics are in here too: they have the same stat block,
#: they simply leave most of it at zero.
ARMOUR: tuple[TypeGen, ...] = (
    TypeGen.aHelmet,
    TypeGen.aPants,
    TypeGen.aShoes,
    TypeGen.aShirt,
    TypeGen.aChatRingMTX,
    TypeGen.aTrophy,
    TypeGen.aPendant,
    TypeGen.aHelmetMTX,
    TypeGen.aRing,
    TypeGen.aCape,
    TypeGen.aNametag,
    TypeGen.aGown,
)

#: Tools whose power is skill power. Traps and skulls are tools as well, but
#: each carries something extra, so they get their own models.
TOOLS: tuple[TypeGen, ...] = (
    TypeGen.aHatchet,
    TypeGen.aFishingRod,
    TypeGen.aBugNet,
    TypeGen.aPick,
    TypeGen.aDNAgun,
)

#: The four obol shapes. The shape is the slot it fits, not the bonus it rolls.
OBOLS: tuple[TypeGen, ...] = (
    TypeGen.aObolCircle,
    TypeGen.aObolSquare,
    TypeGen.aObolSparkle,
    TypeGen.aObolHexagon,
)


class SpecificItemRepo(Repository[BaseItem]):
    """Every item, built as one of twenty models chosen by ``typeGen``.

    Unlike `ItemDetailRepo`, which reads only the ``common`` block, this reads
    whole definitions: an armour piece's stats and a food's description lines
    live in the other two blocks. The two repositories therefore read the same
    sections and mean different things by them, which is why the common block is
    parsed twice rather than shared -- `ItemDetailRepo` is the item *table*, and
    this is the items.

    An item whose ``typeGen`` no model claims is exported as a plain `BaseItem`
    and the type is recorded as a problem. Collecting them in a local set and
    printing it loses 41 items on 1.19 without a trace.

    **One of three repositories over the same 2,461 items**, with `ItemRepo`
    holding the joins -- recipe, sources, set, slab position -- and
    `ItemDetailRepo` the common block on its own. All three key by the internal
    name.

    **Where a field here and the same field in `ItemDetailRepo` disagree, this
    one is the answer to take**: 280 rows differ on ``display_name``, every one a
    card resolved to its real name rather than the game's ``DONTFILL`` marker,
    and 128 differ on ``Type``, which is narrower here -- ``Combat Stamp`` rather
    than ``Stamp``.
    """

    section_prefix = ITEM_SECTION_PREFIX
    category = "Item"
    #: Keyed by item internal names. `names_from` is deliberately unset -- it would
    #: overwrite the 280 display names this repository is the answer for -- so the
    #: namespace is declared on its own, for the renderers that draw a row as the
    #: thing it names.
    keys_are = NameSource.ITEM
    ts_keyed = True

    details: ItemDetailRepo
    cards: CardRepo
    drop_chances: CardDropChanceRepo
    keychain_bonuses: KeychainBonusRepo
    statues: StatueRepo
    tackle: FishingToolkitRepo
    stamp_descriptions: StampDescriptionRepo
    storage_orders: StorageOrderRepo
    trap_boxes: TrapBoxRepo

    def build(self) -> None:
        builders = self._builders()
        unhandled: dict[str, int] = {}
        for section_name in self.resolved_sections():
            for internal_name, entry in self.section(section_name).items():
                try:
                    definition = ItemDefinition.parse(internal_name, entry)
                except (KeyError, ValueError) as error:
                    self.version.problem(f"item {internal_name!r}: {error}")
                    continue
                kind = definition.detail.type_gen
                builder = builders.get(kind)
                if builder is None:
                    unhandled[kind.value] = unhandled.get(kind.value, 0) + 1
                    builder = BaseItem.from_definition
                try:
                    made = builder(definition)
                except ValueError as error:
                    self.version.problem(f"item {internal_name!r}: {error}")
                    continue
                # A display name the wiki has to change, applied HERE rather
                # than in `ItemDetail`: the base layer holds what the game
                # ships, and which of two items with one name keeps the plain
                # title is the wiki's decision, not the game's.
                instead = display_names().get(internal_name)
                if instead:
                    made = made.model_copy(update={"display_name": instead})
                self.add(internal_name, made)
        for unclaimed, count in sorted(unhandled.items()):
            self.version.problem(
                f"SpecificItemRepo: {count} item(s) of type {unclaimed!r} have no "
                f"model; exported as plain items. Add one in "
                f"models/item/specific/ if they carry more than a name."
            )

    # ------------------------------------------------------------------
    # Dispatch
    # ------------------------------------------------------------------

    def _builders(self) -> dict[TypeGen, Callable[[ItemDefinition], BaseItem]]:
        """Which model each ``typeGen`` becomes.

        A table rather than a chain of twenty ``elif``s, so that adding a type
        is one line and a type appearing twice is a syntax error rather than an
        unreachable branch. A chain of ``elif``s has both problems.

        Built per instance rather than at module level because half the entries
        are bound methods: the types that need a lookup in another repository.
        """
        table: dict[TypeGen, Callable[[ItemDefinition], BaseItem]] = {
            **dict.fromkeys(DESCRIBED, DescItem.from_definition),
            **dict.fromkeys(BARE, BaseItem.from_definition),
            **dict.fromkeys(ARMOUR, ArmourItem.from_definition),
            **dict.fromkeys(TOOLS, ToolItem.from_definition),
            **dict.fromkeys(OBOLS, ObolItem.from_definition),
            TypeGen.aWeapon: WeaponItem.from_definition,
            TypeGen.aSkull: SkullItem.from_definition,
            TypeGen.bOre: OreItem.from_definition,
            TypeGen.dStone: StoneItem.from_definition,
            TypeGen.aTrap: self._trap,
            TypeGen.aKeychain: self._keychain,
            TypeGen.aCarryBag: CarryBagItem.from_definition,
            TypeGen.aStorageChest: self._chest,
            TypeGen.aInventoryBag: self._inventory_bag,
            TypeGen.aStamp: self._stamp,
            TypeGen.dStatueStone: self._statue,
            TypeGen.dFishToolkit: self._tackle,
            TypeGen.dCard: self._card,
            TypeGen.cFood: self._food,
            TypeGen.cOil: self._food,
        }
        return table

    # ------------------------------------------------------------------
    # The types that need something from another repository
    # ------------------------------------------------------------------

    def _food(self, definition: ItemDefinition) -> BaseItem:
        if definition.detail.type == GOLDEN_FOOD:
            return GoldenFoodItem.from_definition(definition)
        return FoodItem.from_definition(definition)

    def _trap(self, definition: ItemDefinition) -> BaseItem:
        # Traps are numbered from 1 and the ladder table from 0.
        index = definition.detail.item_id - 1
        ladders = self.trap_boxes.as_list
        ladder = ladders[index] if 0 <= index < len(ladders) else None
        return TrapBoxItem.from_definition(definition, trap_box=ladder)

    def _keychain(self, definition: ItemDefinition) -> BaseItem:
        bonuses = self.keychain_bonuses.get(definition.detail.internal_name)
        # " OR ", not a comma: a keychain rolls one of its bonuses, and a
        # comma would read as though it got all of them.
        rendered = (
            " OR ".join(bonus.render() for bonus in bonuses.bonuses)
            if bonuses is not None
            else ""
        )
        return KeychainItem.from_definition(definition, bonus=rendered)

    def _chest(self, definition: ItemDefinition) -> BaseItem:
        entry = self.storage_orders.get(definition.detail.internal_name)
        return ChestItem.from_definition(
            definition, order=None if entry is None else entry.order
        )

    def _inventory_bag(self, definition: ItemDefinition) -> BaseItem:
        entry = self.storage_orders.get(definition.detail.internal_name)
        return InvBagItem.from_definition(
            definition, order=None if entry is None else entry.order
        )

    def _stamp(self, definition: ItemDefinition) -> BaseItem:
        book, number = StampItem.place_of(definition)
        descriptions = self.stamp_descriptions.get(book)
        bonus = ""
        if descriptions is not None and number <= len(descriptions.descriptions):
            bonus = descriptions.descriptions[number - 1]
        return StampItem.from_definition(definition, bonus=bonus)

    def _statue(self, definition: ItemDefinition) -> BaseItem:
        statues = self.statues.as_list
        index = definition.detail.item_id
        statue = statues[index] if 0 <= index < len(statues) else None
        return StatueItem.from_definition(definition, statue=statue)

    def _tackle(self, definition: ItemDefinition) -> BaseItem:
        toolkit = self.tackle.get(definition.detail.internal_name)
        return FishingToolkitItem.from_definition(definition, toolkit=toolkit)

    def _card(self, definition: ItemDefinition) -> BaseItem:
        """A card, named by the repository that owns the naming rule.

        The rule -- crystals, the ore collision, the two Ghosts -- lives in
        `CardRepo` and not here, because `AssetRepo` reaches a card through its
        artwork and needs the same answer.
        """
        internal_name = definition.detail.internal_name
        card = self.cards.get(internal_name.removeprefix("Cards"))
        chance = self.drop_chances.get(internal_name)
        return CardItem.from_definition(
            definition,
            display_name=UNNAMED_CARD if card is None else card.display_name,
            card=card,
            drop_chance=None if chance is None else chance.drop_chance,
        )
