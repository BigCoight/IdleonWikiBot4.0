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

from idleonwikibot.facts.dungeons.flurbo_keychains import FLURBO_KEYCHAINS
from idleonwikibot.facts.misc.away_candy_talent import AWAY_CANDY_TALENT
from idleonwikibot.facts.misc.random_event_loot import RANDOM_EVENT_LOOT
from idleonwikibot.facts.world2.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.item.item_source import ItemSource, ItemSources
from idleonwikibot.repos.arcade.arcade_bucket_draw_repo import ArcadeBucketDrawRepo
from idleonwikibot.repos.arcade.arcade_grant_facts import ArcadeGrantFacts
from idleonwikibot.repos.arcade.arcade_odds_repo import ArcadeOddsRepo
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.card.card_repo import CardRepo
from idleonwikibot.repos.dungeons.dungeon_flurbo_shop_repo import DungeonFlurboShopRepo
from idleonwikibot.repos.dungeons.dungeon_keychain_bonus_repo import (
    DungeonKeychainBonusRepo,
)
from idleonwikibot.repos.dungeons.dungeon_kill_facts import DungeonKillFacts
from idleonwikibot.repos.enemy.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemy.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemy.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.anvil_production_repo import AnvilProductionRepo
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.item.card_drop_chance_repo import CardDropChanceRepo
from idleonwikibot.repos.item.item_code_grant_repo import ItemCodeGrantRepo
from idleonwikibot.repos.item.obol_stack_repo import ObolStackRepo
from idleonwikibot.repos.item.sources import (
    crafted,
    drops,
    opened,
    rewards,
    shops,
)
from idleonwikibot.repos.item.sources.drops import ITEM_DROPS, rolled_chance
from idleonwikibot.repos.item.timely_source_repo import TimelySourceRepo
from idleonwikibot.repos.item.trapping_critter_repo import TrappingCritterRepo
from idleonwikibot.repos.item.vendor_repo import VendorRepo
from idleonwikibot.repos.misc.card_pack_card_repo import CardPackCardRepo
from idleonwikibot.repos.misc.crossover_reward_facts import CrossoverRewardFacts
from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.misc.event_box_drop_repo import EventBoxDropRepo
from idleonwikibot.repos.misc.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.misc.item_use_outcome_repo import ItemUseOutcomeRepo
from idleonwikibot.repos.misc.killroy_skull_shop_repo import KillroySkullShopRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.misc.obol_rule_repo import ObolRuleRepo
from idleonwikibot.repos.misc.random_event_reward_repo import RandomEventRewardRepo
from idleonwikibot.repos.misc.star_sign_repo import StarSignRepo
from idleonwikibot.repos.misc.task_shop_upgrade_repo import TaskShopUpgradeRepo
from idleonwikibot.repos.namedlist.obol_rarity_repo import ObolRarityRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.overrides import code_grant_names, worlds
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.talent.birthday_gift_drop_facts import BirthdayGiftDropFacts
from idleonwikibot.repos.talent.talent_repo import TalentRepo
from idleonwikibot.repos.weeklyboss.weekly_boss_shop_repo import WeeklyBossShopRepo
from idleonwikibot.repos.world1.forge_material_repo import ForgeOreRepo
from idleonwikibot.repos.world1.skilling_node_repo import SkillingNodeRepo
from idleonwikibot.repos.world2.alchemy_bubble_repo import AlchemyBubbleRepo
from idleonwikibot.repos.world2.alchemy_liquid_shop_cost_repo import (
    AlchemyLiquidShopCostRepo,
)
from idleonwikibot.repos.world2.alchemy_rules_facts import AlchemyShopRewardFacts
from idleonwikibot.repos.world2.fishing_pool_repo import FishingPoolRepo
from idleonwikibot.repos.world2.post_office_order_repo import PostOfficeOrderRepo
from idleonwikibot.repos.world3.refinery_cost_repo import RefineryCostRepo
from idleonwikibot.repos.world3.worship_totem_repo import WorshipTotemRepo
from idleonwikibot.repos.world7.royal_parchment_drops_facts import (
    RoyalParchmentDropsFacts,
)

#: Read from here by the item subject and `DetDropsRepo`; defined with their routes.
__all__ = ["ITEM_DROPS", "ItemSourceRepo", "rolled_chance"]

#: How the bundle names an actor type's own behaviour and a map's own behaviour.
#: The number in each is an id one of the game's own tables gives a name to -- a
#: resource id in the first, a scene id in the second -- which is what makes a
#: handler nameable at all.
ACTOR_PREFIX = "scripts.ActorEvents_"
SCENE_PREFIX = "scripts.SceneEvents_"

#: Stencyl's own numbered tables, packed beside the bundle. Absent where a
#: capture had no asset blob to read them out of, which costs the handler names
#: and nothing else.
RESOURCES_SECTION = "_resources"
SCENES_SECTION = "_scenes"

class ItemSourceRepo(Repository[ItemSources]):
    """Every item, with every place it comes from, keyed by internal name.

    An aggregator. The routes, by family (`repos/item/sources/`): a monster's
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

    def _monster(self, reference: str) -> tuple[str, SourceNamedBy]:
        """A monster's display name, or an admitted gap.

        Five references in the drop tables are tables rather than monsters -- a
        boss's shared list, the giant-mob mechanic, two extra tree nodes -- and
        `scripts.MonsterDefinitions` defines none of them. Their drops are real
        and are kept; naming one after the monster whose list it most resembles
        would be an invention, because the chances differ.
        """
        monster = self.monsters.get(reference)
        if monster is None:
            return "", SourceNamedBy.Unnamed
        return str(monster.name), SourceNamedBy.Monster

    def _map(self, index: str) -> tuple[str, SourceNamedBy]:
        """The name of the map a shop stands on, by the index the shop carries."""
        for candidate in self.maps.as_list:
            if str(candidate.id) == index:
                return str(candidate.name), SourceNamedBy.Map
        return "", SourceNamedBy.Unnamed

    def _world(self, shop: int) -> tuple[str, SourceNamedBy]:
        """The world a task shop belongs to, by its position in the section.

        The shops are laid out in world order and each one says which world it
        is: one line of every shop reads "All <world> Mobs respawn". A shop
        inserted out of order would rename every later one, which is why the
        alignment is checked against the game's own text rather than assumed.
        """
        names = worlds()
        if 0 <= shop < len(names):
            return names[shop], SourceNamedBy.World
        return "", SourceNamedBy.Unnamed

    def _table(self, section: str) -> dict[int, str]:
        """One of Stencyl's numbered tables, as id to name.

        Empty where the capture had no packed asset blob to read it out of. That
        costs the handler names and nothing else, so it is not an error -- a
        bundle handed over on its own has no blob beside it.
        """
        if not self.version.has_section(section):
            return {}
        return {
            int(row["id"]): str(row.get("name") or "")
            for row in self.version.section(section)
            if row.get("id") is not None
        }

    def _handler_names(self) -> dict[str, tuple[str, SourceNamedBy]]:
        """Every handler this build can name, and how each name was arrived at.

        Two routes, and neither shows the handler itself. A person's entry in
        `overrides/names/code_grants.toml` says what a handler is; a scene
        handler numbers a map, and the game's own scene and map tables spell that
        out without anybody's help.

        **A written entry carries the name Stencyl's table gave its number, and
        that is checked here.** The number is the identity and the name is the
        evidence, so an entry whose evidence no longer matches is describing
        something else: it is dropped with a problem recorded, never carried.
        Where the table is absent there is nothing to check against and the entry
        stands, for the reason :meth:`_table` gives.
        """
        actors = self._table(RESOURCES_SECTION)
        scenes = self._table(SCENES_SECTION)
        resolved: dict[str, tuple[str, SourceNamedBy]] = {}
        for one in code_grant_names().values():
            table = scenes if one.handler.startswith(SCENE_PREFIX) else actors
            number = _numbered(one.handler)
            shipped = table.get(number) if number is not None else None
            if shipped is not None and shipped != one.actor:
                self.version.problem(
                    f"overrides/names/code_grants.toml calls {one.handler} "
                    f"{one.actor!r}; the game's table now names that number "
                    f"{shipped!r}, so the entry describes something else"
                )
                continue
            resolved[one.handler] = (one.name, SourceNamedBy.Handler)
        for reference in self._references():
            if reference in resolved or not reference.startswith(SCENE_PREFIX):
                continue
            number = _numbered(reference)
            internal = scenes.get(number, "") if number is not None else ""
            row = self.maps.get(internal) if internal else None
            if row is not None:
                resolved[reference] = (str(row.name), SourceNamedBy.Scene)
        return resolved

    def _references(self) -> set[str]:
        """Every handler `ItemCodeGrantRepo` records, once each."""
        return {
            str(grant.reference)
            for entry in self.code.as_list
            for grant in entry.grants
        }


    def _item(self, item: str) -> tuple[str, SourceNamedBy]:
        """An item's display name, for a source that is an item: a box, an item used."""
        name = self.names.resolved(NameSource.ITEM, item)
        return (name, SourceNamedBy.Item) if name else ("", SourceNamedBy.Unnamed)


    # ------------------------------------------------------------------
    # Routes: each hands its family's function the repositories it reads
    # ------------------------------------------------------------------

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

    def _code(self, found: dict[str, list[ItemSource]]) -> None:
        names = self._handler_names()
        rewards.code_grants(self.code, names, self._places(names), found)

    def _places(
        self, names: dict[str, tuple[str, SourceNamedBy]]
    ) -> dict[str, SourceKind]:
        """The named handlers that are places, to the kind each publishes as.

        Only a handler whose name survived the evidence check counts, and a
        `publish_as` that is no `SourceKind` is reported and ignored.
        """
        places: dict[str, SourceKind] = {}
        for handler, one in code_grant_names().items():
            if not one.publish_as or handler not in names:
                continue
            try:
                places[handler] = SourceKind(one.publish_as)
            except ValueError:
                self.version.problem(
                    f"overrides/names/code_grants.toml publishes {handler} as "
                    f"{one.publish_as!r}, which is no source kind"
                )
        return places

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

    def _forge(self, found: dict[str, list[ItemSource]]) -> None:
        if self.ores is not None:
            crafted.forge(self.ores, found)

    def _obol_combining(self, found: dict[str, list[ItemSource]]) -> None:
        if self.obols is not None and self.rarities is not None:
            crafted.obol_combining(self.obols, self.rarities, self._item, found)


def _numbered(handler: str) -> int | None:
    """The id in ``scripts.ActorEvents_124._customBlock_dungeonKill``, or None.

    Split on the two separators rather than matched with an expression. The shape
    is a known prefix, digits and a dot, and a pattern written against the game's
    own symbols is what the tree-sitter rule exists to keep out of this codebase.
    """
    for prefix in (ACTOR_PREFIX, SCENE_PREFIX):
        if handler.startswith(prefix):
            number = handler[len(prefix) :].split(".", 1)[0]
            return int(number) if number.isdigit() else None
    return None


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
