"""Where every item comes from, gathered from every table that gives one out.

This is the largest join in the project -- eighteen repositories -- and it is
the one `ItemRepo` waits on. Each route below reads a repository that is already
built and turns "this table gives out that item" into a row on the item.

**A reference to an item is not a source of it.** Forty-nine repositories name an
item id and half of them are saying something else entirely: that it has a
picture, a slab position, a set. Which is which is written down in
`overrides/names/item_routes.toml`, and a route added here without an entry there
is a route nobody has decided about.

**A route that cannot run is reported, not skipped.** An item with no sources is
an ordinary thing -- most items have none -- but a whole route going quiet is
not, and the difference is invisible in the output unless it is said.

**Every route says how it named what it found.** A source carries a
`SourceNamedBy`, so an empty ``name`` can be read: the anvil never needed one,
and a drop table with no monster behind it is a gap nobody has filled. A route
that cannot name its source leaves the name empty and records `Unnamed`; it
never reaches for a plausible-looking table.

**`ignored_enemies` is not applied here.** That list answers which monsters a
player farms, which is `DetDropsRepo`'s question. This one asks where an item
comes from, and a dungeon boss, a seasonal monster and the forge are all answers
to it. The two repositories disagree about those rows deliberately.
"""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.models.items.item_source import ItemSource, ItemSources
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.drop_tables import DropTableReads
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.cards.card_drop_chance_repo import CardDropChanceRepo
from idleonwikibot.repos.cards.card_packs.card_pack_card_repo import CardPackCardRepo
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.events.birthday_gift_drop_facts import BirthdayGiftDropFacts
from idleonwikibot.repos.events.crossover_reward_facts import CrossoverRewardFacts
from idleonwikibot.repos.events.event_box_drop_repo import EventBoxDropRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.general.random_events.random_event_reward_repo import (
    RandomEventRewardRepo,
)
from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo
from idleonwikibot.repos.items import crafted
from idleonwikibot.repos.items.drops import ITEM_DROPS, rolled_chance
from idleonwikibot.repos.items.item_code_grant_repo import ItemCodeGrantRepo
from idleonwikibot.repos.items.item_source_code import ItemSourceCodeRoutes
from idleonwikibot.repos.items.item_source_routes import ItemSourceRoutes
from idleonwikibot.repos.items.item_use_outcome_repo import ItemUseOutcomeRepo
from idleonwikibot.repos.items.timely_source_repo import TimelySourceRepo
from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.world_1.anvil.anvil_production_repo import AnvilProductionRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.world_1.dungeons.dungeon_kill_facts import DungeonKillFacts
from idleonwikibot.repos.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop_repo import (
    DungeonFlurboShopRepo,
)
from idleonwikibot.repos.world_1.dungeons.keychains.dungeon_keychain_bonus_repo import (
    DungeonKeychainBonusRepo,
)
from idleonwikibot.repos.world_1.forge.forge_material_repo import ForgeOreRepo
from idleonwikibot.repos.world_1.star_signs.star_sign_repo import StarSignRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_liquid_shop_cost_repo import (
    AlchemyLiquidShopCostRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts import AlchemyShopRewardFacts
from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import (
    ArcadeBucketDrawRepo,
)
from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import ArcadeOddsRepo
from idleonwikibot.repos.world_2.fishing.fishing_pool_repo import FishingPoolRepo
from idleonwikibot.repos.world_2.killroy.skull_shop.killroy_skull_shop_repo import (
    KillroySkullShopRepo,
)
from idleonwikibot.repos.world_2.obols.obol_rarity_repo import ObolRarityRepo
from idleonwikibot.repos.world_2.obols.obol_rule_repo import ObolRuleRepo
from idleonwikibot.repos.world_2.obols.obol_stack_repo import ObolStackRepo
from idleonwikibot.repos.world_2.post_office.post_office_order_repo import (
    PostOfficeOrderRepo,
)
from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_shop_repo import (
    WeeklyBossShopRepo,
)
from idleonwikibot.repos.world_3.construction.refinery_cost_repo import RefineryCostRepo
from idleonwikibot.repos.world_3.trapping.trapping_critter_repo import TrappingCritterRepo
from idleonwikibot.repos.world_3.worship.worship_totem_repo import WorshipTotemRepo
from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts,
)

#: Read from here by the item subject and `DetDropsRepo`; defined with their routes.
__all__ = ["ITEM_DROPS", "ItemSourceRepo", "rolled_chance"]


class ItemSourceRepo(ItemSourceCodeRoutes, ItemSourceRoutes, DropTableReads, Repository[ItemSources]):
    """Every item, with every place it comes from, keyed by internal name.

    An aggregator. The routes, by family (`repos/items/sources/`): a monster's
    own drops and the shared drop tables it can roll onto, the fishing pools,
    the harvesting nodes and the traps; six kinds of shop, the Liquid Shop
    among them; the time-limited sources (event boxes, event minigames and the
    Limited Specials, every edition and period), card packs and what one item
    gives when used; quest and post office rewards, a random event boss's
    unique drop, Arcade balls, the Idle Skilling Crossover and the Level Up
    Gift bubble; anvil recipes and production, the refinery, the forge and
    obol combining; what the game's own code hands out; and the hand-written
    table for what the game says nowhere. A code grant compiled into the
    behaviour a named route reads is that route's hand-out, unnamed, and is
    left out where the route gives the item.

    **A repository may only be a route here if it has been decided to be one.**
    `overrides/names/item_routes.toml` holds the verdict for every repository
    that names an item and the reasoning behind it; most of them are *mentions*
    and mining them would source an item from its own artwork. Every source
    carries the ``origin`` it was read out of, so a wrong one is traced back to
    its route rather than argued about.

    **One source per distinct claim.** The game's own tables list the same row
    more than once -- a shared table naming a monster twice, a handler granting
    an item at several points -- and a join reproduces every copy. Byte-identical
    sources on one item are collapsed here rather than upstream, because each of
    those repositories is faithfully reporting a table that really does repeat
    itself. Two rows differing in chance or quantity are two claims and both
    stay.

    Only items that come from *somewhere* get a row. `ItemRepo` carries the
    absence for the rest, which is where a reader looking up an item will be.
    """

    sections = ()
    place = Place("Items")
    facts_optional = True
    names_from = NameSource.ITEM

    enemies: MonsterDropRepo
    recipes: AnvilRecipeRepo
    anvil: AnvilProductionRepo
    vendors: VendorRepo
    gems: GemShopItemRepo
    #: None for a build older than this table; see `Repository.optional_dependencies`.
    flurbo: DungeonFlurboShopRepo | None
    skulls: KillroySkullShopRepo | None
    quests: NpcRepo | None
    post: PostOfficeOrderRepo
    tables: DropTableRepo
    sub_tables: DropTableSourceRepo
    fishing: FishingPoolRepo
    refinery: RefineryCostRepo
    #: None for a build older than this table; see `Repository.optional_dependencies`.
    weekly: WeeklyBossShopRepo | None
    task_shop: TaskShopUpgradeRepo
    code: ItemCodeGrantRepo
    monsters: MonsterRepo
    maps: MapRepo
    timely: TimelySourceRepo
    uses: ItemUseOutcomeRepo
    #: None for a build older than this table; see `Repository.optional_dependencies`.
    random_events: RandomEventRewardRepo | None
    names: DisplayNameRepo
    #: The routes added for what the game hands out outside its tables. Each is
    #: None for a build older than its table and its route then gives nothing.
    cards: CardPackCardRepo | None
    liquid_rewards: AlchemyShopRewardFacts | None
    liquid_purchases: AlchemyLiquidShopCostRepo | None
    bubbles: AlchemyBubbleRepo | None
    arcade_odds: ArcadeOddsRepo | None
    arcade_grants: ArcadeGrantFacts | None
    arcade_draws: ArcadeBucketDrawRepo | None
    crossover: CrossoverRewardFacts | None
    nodes: SkillingNodeRepo | None
    critters: TrappingCritterRepo | None
    ores: ForgeOreRepo | None
    obols: ObolRuleRepo | None
    rarities: ObolRarityRepo | None
    keychains: DungeonKeychainBonusRepo | None
    stacks: ObolStackRepo | None
    totems: WorshipTotemRepo | None
    box_drops: EventBoxDropRepo | None
    dungeon_kills: DungeonKillFacts | None
    cards_held: CardRepo | None
    card_chances: CardDropChanceRepo | None
    parchments: RoyalParchmentDropsFacts | None
    gifts: BirthdayGiftDropFacts | None
    talents: TalentRepo | None
    signs: StarSignRepo | None

    def build(self) -> None:
        found: dict[str, list[ItemSource]] = defaultdict(list)

        self._timely(found)
        self._item_uses(found)
        self._random_events(found)
        self._random_event_loot(found)
        self._away_candy(found)
        self._star_sign_drops(found)
        self._birthday_gift(found)
        self._card_packs(found)
        self._obol_stacks(found)
        self._event_box_drops(found)
        self._level_up_gift(found)
        self._arcade(found)
        self._crossover(found)

        self._drops(found)
        self._drop_tables(found)
        self._recipes(found)
        self._anvil(found)
        self._refinery(found)
        self._fishing(found)
        self._harvests(found)
        self._trapping(found)
        self._worship(found)
        self._card_choices(found)
        self._dungeon_kills(found)
        self._parchments(found)
        self._forge(found)
        self._obol_combining(found)
        self._shops(found)
        self._liquid_shop(found)
        self._loot_dice(found)
        self._weekly_shop(found)
        self._task_shop(found)
        self._quests(found)
        self._post_office(found)
        self._code(found)

        for item in sorted(found):
            self.add(item, ItemSources(item=item, sources=_unique(found[item])))

    # ------------------------------------------------------------------
    # Naming
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # Routes: each hands its family's function the repositories it reads
    # ------------------------------------------------------------------


    def _forge(self, found: dict[str, list[ItemSource]]) -> None:
        if self.ores is not None:
            crafted.forge(self.ores, found)

    def _obol_combining(self, found: dict[str, list[ItemSource]]) -> None:
        if self.obols is not None and self.rarities is not None:
            crafted.obol_combining(self.obols, self.rarities, self._item, found)


def _unique(sources: list[ItemSource]) -> list[ItemSource]:
    """One item's sources with the byte-identical repeats dropped, order kept.

    An identical source says nothing the first copy has not, and the game's own
    tables repeat rows often enough that a join produces hundreds of them. Two
    sources differing anywhere -- a second chance, a second quantity, a second
    quest -- are two claims and both are kept.
    """
    seen: set[str] = set()
    kept: list[ItemSource] = []
    for source in sources:
        signature = source.model_dump_json()
        if signature in seen:
            continue
        seen.add(signature)
        kept.append(source)
    return kept
