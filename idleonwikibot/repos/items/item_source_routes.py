"""One route per kind of source: drops, shops, rewards, recipes and the rest, each read from its repository."""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.facts.cards.card_choices import CARD_CHOICES
from idleonwikibot.facts.general.random_events.random_event_loot import RANDOM_EVENT_LOOT
from idleonwikibot.facts.talents.away_candy_talent import AWAY_CANDY_TALENT
from idleonwikibot.facts.world_1.dungeons.keychains.flurbo_keychains import (
    FLURBO_KEYCHAINS,
)
from idleonwikibot.facts.world_2.alchemy.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos.items import crafted, drops, opened, rewards, shops

if TYPE_CHECKING:
    from pydantic import BaseModel

    from idleonwikibot.core.extract.facts import Fact
    from idleonwikibot.repos._core.version import Version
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
    from idleonwikibot.repos.events.birthday_gift_drop_facts import BirthdayGiftDropFacts
    from idleonwikibot.repos.events.crossover_reward_facts import CrossoverRewardFacts
    from idleonwikibot.repos.events.event_box_drop_repo import EventBoxDropRepo
    from idleonwikibot.repos.general.random_events.random_event_reward_repo import (
        RandomEventRewardRepo,
    )
    from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo
    from idleonwikibot.repos.items.item_use_outcome_repo import ItemUseOutcomeRepo
    from idleonwikibot.repos.items.timely_source_repo import TimelySourceRepo
    from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo
    from idleonwikibot.repos.npcs.npc_repo import NpcRepo
    from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo
    from idleonwikibot.repos.talents.talent_repo import TalentRepo
    from idleonwikibot.repos.world_1.anvil.anvil_production_repo import (
        AnvilProductionRepo,
    )
    from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
    from idleonwikibot.repos.world_1.dungeons.dungeon_kill_facts import DungeonKillFacts
    from idleonwikibot.repos.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop_repo import (
        DungeonFlurboShopRepo,
    )
    from idleonwikibot.repos.world_1.dungeons.keychains.dungeon_keychain_bonus_repo import (
        DungeonKeychainBonusRepo,
    )
    from idleonwikibot.repos.world_1.star_signs.star_sign_repo import StarSignRepo
    from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
        AlchemyBubbleRepo,
    )
    from idleonwikibot.repos.world_2.alchemy.alchemy_liquid_shop_cost_repo import (
        AlchemyLiquidShopCostRepo,
    )
    from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts import (
        AlchemyShopRewardFacts,
    )
    from idleonwikibot.repos.world_2.arcade.arcade_bucket_draw_repo import (
        ArcadeBucketDrawRepo,
    )
    from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
    from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import ArcadeOddsRepo
    from idleonwikibot.repos.world_2.fishing.fishing_pool_repo import FishingPoolRepo
    from idleonwikibot.repos.world_2.killroy.skull_shop.killroy_skull_shop_repo import (
        KillroySkullShopRepo,
    )
    from idleonwikibot.repos.world_2.obols.obol_stack_repo import ObolStackRepo
    from idleonwikibot.repos.world_2.post_office.post_office_order_repo import (
        PostOfficeOrderRepo,
    )
    from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_shop_repo import (
        WeeklyBossShopRepo,
    )
    from idleonwikibot.repos.world_3.construction.refinery_cost_repo import (
        RefineryCostRepo,
    )
    from idleonwikibot.repos.world_3.trapping.trapping_critter_repo import (
        TrappingCritterRepo,
    )
    from idleonwikibot.repos.world_3.worship.worship_totem_repo import WorshipTotemRepo
    from idleonwikibot.repos.world_6.royal_armory.royal_parchment_drops_facts import (
        RoyalParchmentDropsFacts,
    )


class ItemSourceRoutes:
    """One route per kind of source: drops, shops, rewards, recipes and the rest, each read from its repository."""

    if TYPE_CHECKING:
        def _map(self, index: str) -> tuple[str, SourceNamedBy]: ...
        def _monster(self, reference: str) -> tuple[str, SourceNamedBy]: ...
        def _world(self, shop: int) -> tuple[str, SourceNamedBy]: ...
        anvil: AnvilProductionRepo
        arcade_draws: ArcadeBucketDrawRepo | None
        arcade_grants: ArcadeGrantFacts | None
        arcade_odds: ArcadeOddsRepo | None
        box_drops: EventBoxDropRepo | None
        bubbles: AlchemyBubbleRepo | None
        card_chances: CardDropChanceRepo | None
        cards: CardPackCardRepo | None
        cards_held: CardRepo | None
        critters: TrappingCritterRepo | None
        crossover: CrossoverRewardFacts | None
        dungeon_kills: DungeonKillFacts | None
        enemies: MonsterDropRepo
        def fact[M: BaseModel](self, fact: Fact[M]) -> M | None: ...
        fishing: FishingPoolRepo
        flurbo: DungeonFlurboShopRepo | None
        gems: GemShopItemRepo
        gifts: BirthdayGiftDropFacts | None
        keychains: DungeonKeychainBonusRepo | None
        liquid_purchases: AlchemyLiquidShopCostRepo | None
        liquid_rewards: AlchemyShopRewardFacts | None
        names: DisplayNameRepo
        nodes: SkillingNodeRepo | None
        parchments: RoyalParchmentDropsFacts | None
        post: PostOfficeOrderRepo
        quests: NpcRepo | None
        random_events: RandomEventRewardRepo | None
        recipes: AnvilRecipeRepo
        refinery: RefineryCostRepo
        signs: StarSignRepo | None
        skulls: KillroySkullShopRepo | None
        stacks: ObolStackRepo | None
        sub_tables: DropTableSourceRepo
        tables: DropTableRepo
        talents: TalentRepo | None
        task_shop: TaskShopUpgradeRepo
        timely: TimelySourceRepo
        totems: WorshipTotemRepo | None
        uses: ItemUseOutcomeRepo
        vendors: VendorRepo
        version: Version
        weekly: WeeklyBossShopRepo | None

    def _item(self, item: str) -> tuple[str, SourceNamedBy]:
        """An item's display name, for a source that is an item: a box, an item used."""
        name = self.names.resolved(NameSource.ITEM, item)
        return (name, SourceNamedBy.Item) if name else ("", SourceNamedBy.Unnamed)

    def _drops(self, found: dict[str, list[ItemSource]]) -> None:
        drops.monster_drops(self.enemies, self._monster, found)

    def _drop_tables(self, found: dict[str, list[ItemSource]]) -> None:
        drops.shared_drops(self.tables, self.sub_tables, self._monster, found)

    def _fishing(self, found: dict[str, list[ItemSource]]) -> None:
        drops.fishing(self.fishing, found)

    def _shops(self, found: dict[str, list[ItemSource]]) -> None:
        shops.vendors(self.vendors, self._map, found)
        shops.gem_shop(self.gems, found)
        chains = self.fact(FLURBO_KEYCHAINS)
        if chains is None:
            self.version.problem("flurbo_keychains was not read: the Flurbo Shop's rows are given no source")
        else:
            shops.flurbo_shop(self.flurbo, self.keychains, dict(enumerate(chains.tiers)), found)
        shops.skull_shop(self.skulls, found)

    def _weekly_shop(self, found: dict[str, list[ItemSource]]) -> None:
        shops.weekly_shop(self.weekly, found)

    def _task_shop(self, found: dict[str, list[ItemSource]]) -> None:
        shops.task_shop(self.task_shop, lambda shop: self._world(int(shop)), found)

    def _timely(self, found: dict[str, list[ItemSource]]) -> None:
        opened.timely(self.timely, self._item, found)

    def _item_uses(self, found: dict[str, list[ItemSource]]) -> None:
        opened.item_uses(self.uses, self._item, found)

    def _random_events(self, found: dict[str, list[ItemSource]]) -> None:
        rewards.random_event_bosses(self.random_events, self._monster, found)

    def _random_event_loot(self, found: dict[str, list[ItemSource]]) -> None:
        loot = self.fact(RANDOM_EVENT_LOOT)
        if loot is None:
            self.version.problem("random_event_loot was not read: a random event boss's loot is given no source")
            return
        rewards.random_event_loot(loot, self._item, found)

    def _worship(self, found: dict[str, list[ItemSource]]) -> None:
        if self.totems is not None:
            rewards.worship(self.totems, self._map, self._item, found)

    def _card_choices(self, found: dict[str, list[ItemSource]]) -> None:
        choices = self.fact(CARD_CHOICES)
        if choices is None:
            self.version.problem("card_choices was not read: the critter and soul cards are given no source")
        elif self.critters is not None and self.totems is not None and self.cards_held is not None:
            critters = [(str(one.internal_name), str(one.display_name)) for one in self.critters.as_list]
            totems = [(int(one.index), str(one.map_index)) for one in self.totems.as_list]
            held = frozenset(f"Cards{key}" for key, _card in self.cards_held.items())
            drops.card_choices(choices, critters, totems, held, self._map, found)

    def _away_candy(self, found: dict[str, list[ItemSource]]) -> None:
        candy = self.fact(AWAY_CANDY_TALENT)
        if candy is None:
            self.version.problem("away_candy_talent was not read: the talent's Time Candy is given no source")
        elif self.talents is not None:
            rewards.away_candy_talent(candy, self.talents, self._item, found)

    def _star_sign_drops(self, found: dict[str, list[ItemSource]]) -> None:
        if self.signs is not None:
            rewards.star_sign_drops(self.signs, self._item, found)

    def _birthday_gift(self, found: dict[str, list[ItemSource]]) -> None:
        if self.gifts is not None and self.talents is not None:
            rewards.birthday_gift(self.gifts, self.talents, self._item, found)

    def _quests(self, found: dict[str, list[ItemSource]]) -> None:
        rewards.quests(self.quests, found)

    def _post_office(self, found: dict[str, list[ItemSource]]) -> None:
        rewards.post_office(self.post, found)

    def _recipes(self, found: dict[str, list[ItemSource]]) -> None:
        crafted.recipes(self.recipes, found)

    def _anvil(self, found: dict[str, list[ItemSource]]) -> None:
        crafted.anvil_production(self.anvil, found)

    def _refinery(self, found: dict[str, list[ItemSource]]) -> None:
        crafted.refinery(self.refinery, found)

    def _harvests(self, found: dict[str, list[ItemSource]]) -> None:
        if self.nodes is not None:
            drops.harvests(self.nodes, self._item, found)

    def _trapping(self, found: dict[str, list[ItemSource]]) -> None:
        if self.critters is not None:
            drops.trapping(self.critters, self._item, found)

    def _dungeon_kills(self, found: dict[str, list[ItemSource]]) -> None:
        if self.dungeon_kills is not None and self.cards_held is not None:
            chances = self.card_chances.dungeon_chances if self.card_chances is not None else None
            drops.dungeon_kills(self.dungeon_kills, self.cards_held, found, chances)

    def _parchments(self, found: dict[str, list[ItemSource]]) -> None:
        rule = self.parchments.row() if self.parchments is not None else None
        if rule is not None:
            drops.parchment_drops(rule, "Royal Guardian", self._monster, found)

    def _liquid_shop(self, found: dict[str, list[ItemSource]]) -> None:
        if self.liquid_rewards is not None and self.liquid_purchases is not None:
            shops.liquid_shop(self.liquid_rewards, self.liquid_purchases, found)

    def _loot_dice(self, found: dict[str, list[ItemSource]]) -> None:
        if self.keychains is not None:
            shops.loot_dice(self.keychains, self._item, found)

    def _card_packs(self, found: dict[str, list[ItemSource]]) -> None:
        if self.cards is not None:
            opened.card_packs(self.cards, self._item, found)

    def _obol_stacks(self, found: dict[str, list[ItemSource]]) -> None:
        if self.stacks is not None:
            opened.obol_stacks(self.stacks, self._item, found)

    def _event_box_drops(self, found: dict[str, list[ItemSource]]) -> None:
        if self.box_drops is not None:
            opened.event_box_drops(self.box_drops, found)

    def _level_up_gift(self, found: dict[str, list[ItemSource]]) -> None:
        gift = self.fact(LEVEL_UP_GIFT)
        if gift is not None and self.bubbles is not None:
            rewards.level_up_gift(gift, self.bubbles, found)

    def _arcade(self, found: dict[str, list[ItemSource]]) -> None:
        if self.arcade_odds is not None and self.arcade_grants is not None:
            rewards.arcade(self.arcade_odds, self.arcade_grants, self.arcade_draws, found)

    def _crossover(self, found: dict[str, list[ItemSource]]) -> None:
        rewards.crossover(self.crossover, found)
