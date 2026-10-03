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

from idleonwikibot.core.extract.event_boxes import INVENTORY
from idleonwikibot.core.extract.event_minigames import SCREEN
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.drop_kind import DropKind
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.item.item_source import ItemSource, ItemSources
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.dungeons.dungeon_flurbo_shop_repo import DungeonFlurboShopRepo
from idleonwikibot.repos.enemy.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemy.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemy.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.anvil_production_repo import AnvilProductionRepo
from idleonwikibot.repos.item.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.item.item_code_grant_repo import ItemCodeGrantRepo
from idleonwikibot.repos.item.timely_source_repo import TimelySourceRepo
from idleonwikibot.repos.item.vendor_repo import VendorRepo
from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.misc.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.misc.item_use_outcome_repo import ItemUseOutcomeRepo
from idleonwikibot.repos.misc.killroy_skull_shop_repo import KillroySkullShopRepo
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.misc.random_event_reward_repo import RandomEventRewardRepo
from idleonwikibot.repos.misc.task_shop_upgrade_repo import TaskShopUpgradeRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.overrides import (
    code_grant_names,
    load,
    placeholder_names,
    worlds,
)
from idleonwikibot.repos.weeklyboss.weekly_boss_shop_repo import WeeklyBossShopRepo
from idleonwikibot.repos.world2.fishing_pool_repo import FishingPoolRepo
from idleonwikibot.repos.world2.post_office_order_repo import PostOfficeOrderRepo
from idleonwikibot.repos.world3.refinery_cost_repo import RefineryCostRepo

#: The drop kinds that name an item. A card is an item -- `CardsA0` is in the
#: item tables -- but a coin, a link to another table and the packed codes for a
#: recipe or a talent book are not.
ITEM_DROPS = frozenset({str(DropKind.Item), str(DropKind.Card)})

#: What a hand-written source names as its origin. Not a repository, and said so
#: plainly: a reader tracing a wrong source has to know whether to open a table
#: or the file somebody wrote by hand.
CUSTOM_ORIGIN = "overrides/tables/custom_sources.toml"

#: The weekly boss shop's two halves. Only the second sells items -- the first is
#: interface skins whose `internal_name` is `UImain_a` and not an item at all --
#: and two of the second half's rows name a *family* (`FoodG`, `EquipmentStatues`)
#: rather than one item, which the item join drops for the same reason a computed
#: drop argument is refused.
WEEKLY_ITEMS = "Items"

#: The behaviour each named route reads, by the kinds it gives. A code grant
#: compiled into the same behaviour is the same hand-out, unnamed, and is
#: replaced where the named route gives the item.
REPLACES = {
    SourceKind.EventBox: f"{INVENTORY}.",
    SourceKind.ItemUse: f"{INVENTORY}.",
    SourceKind.EventMinigame: f"{SCREEN}.",
}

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


def rolled_chance(per_roll: float, rolls: float) -> float:
    """The odds of an item falling from one visit to a shared table.

    `GenerateMonsterDrops` passes `round(rolls * successes)` as the number of
    attempts on a table, so each roll is an independent try at the item.

    The chance of at least one is `1 - (1 - p)^rolls`: about `rolls * p` at the
    rates drops run at, exactly `p` at one roll, and never above 1. A plain
    product is an expected count, not a chance, and exceeds 1 on 7 rows.

    Fractional rolls interpolate: half a roll is about half the odds.
    """
    if per_roll <= 0 or rolls <= 0:
        return 0.0
    if rolls == 1:
        # Exact, where `1 - (1 - p)` loses bits at small `p`.
        return per_roll
    if per_roll >= 1:
        # Certain from one roll: more rolls add nothing, half a roll halves it.
        return min(1.0, rolls)
    return 1.0 - (1.0 - per_roll) ** rolls


class ItemSourceRepo(Repository[ItemSources]):
    """Every item, with every place it comes from, keyed by internal name.

    An aggregator. Sixteen routes run: a monster's own drops and the shared
    drop tables it can roll onto, anvil recipes and anvil production, the
    refinery, the fishing pools, five kinds of shop, quest rewards, post office
    rewards, the time-limited sources (event boxes, event minigames and the
    Limited Specials, every edition and period), what one item gives when
    used, a random event boss's unique drop, what the game's own code hands
    out, and the hand-written table for what the game says nowhere. A code
    grant compiled into the behaviour a named route reads is that route's
    hand-out, unnamed, and is left out where the route gives the item.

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
    category = "Item/Sources"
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

    def build(self) -> None:
        found: dict[str, list[ItemSource]] = defaultdict(list)

        self._timely(found)
        self._item_uses(found)
        self._random_events(found)

        self._drops(found)
        self._drop_tables(found)
        self._recipes(found)
        self._anvil(found)
        self._refinery(found)
        self._fishing(found)
        self._shops(found)
        self._weekly_shop(found)
        self._task_shop(found)
        self._quests(found)
        self._post_office(found)
        self._code(found)
        self._custom(found)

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

    # ------------------------------------------------------------------
    # Routes
    # ------------------------------------------------------------------

    def _drops(self, found: dict[str, list[ItemSource]]) -> None:
        """Every *item* a monster drops.

        A drop table also yields coins, a link to another table, and the codes
        for a recipe or a talent book -- 740 of the 1,782 drops on 1.20a. None of
        those is an item id, so keying on them would file a source under
        `DropTable14` and leave it looking like an item nobody has named. The
        drop's own `kind` says which is which.
        """
        for table in self.enemies.as_list:
            name, named_by = self._monster(str(table.monster))
            for drop in table.drops:
                if str(drop.kind) not in ITEM_DROPS:
                    continue
                found[str(drop.item)].append(
                    ItemSource(
                        kind=SourceKind.Drop,
                        reference=str(table.monster),
                        name=name,
                        named_by=named_by,
                        origin="MonsterDropRepo",
                        quantity=drop.quantity,
                        chance=drop.chance,
                        condition=drop.quest_link or "",
                    )
                )

    def _drop_tables(self, found: dict[str, list[ItemSource]]) -> None:
        """Every item a *shared* drop table gives, and the monsters that reach it.

        The route above reads a monster's own list, which is not all of them: a
        monster can roll onto a shared table and the table decides what falls.
        Both chances are multiplied through the chain, so the number reads as the
        odds of that monster dropping that item -- not the odds of the table
        dropping it once the monster has already rolled onto the table.

        **A table with no sources contributes nothing.** `DropTable14` is an item
        id to nobody, and keying on the table's own name would file a source
        under a monster that does not exist.

        One monster reaches one item through several tables at several rates.
        Every rate is kept: the reference cannot tell them apart, and dropping
        any of them loses a roll the game really makes.
        """
        for name, table in self.tables.items():
            reaching = self.sub_tables.get(name)
            if reaching is None:
                continue
            for drop in table.drops:
                if str(drop.kind) not in ITEM_DROPS:
                    continue
                for source in reaching.sources:
                    shown, named_by = self._monster(str(source.name))
                    found[str(drop.item)].append(
                        ItemSource(
                            kind=SourceKind.Drop,
                            reference=str(source.name),
                            name=shown,
                            named_by=named_by,
                            origin="DropTableRepo",
                            # The item's own quantity; `rolls` is not a
                            # multiplier on it.
                            quantity=float(drop.quantity),
                            chance=float(source.chance)
                            * rolled_chance(float(drop.chance), float(source.rolls)),
                            table=str(source.through) or name,
                            rolls=float(source.rolls),
                            condition=drop.quest_link or "",
                        )
                    )

    def _refinery(self, found: dict[str, list[ItemSource]]) -> None:
        """Every salt the refinery makes.

        The row is keyed by what comes out; ``cost`` is what goes in, and belongs
        to `ItemUsageRepo` rather than here.
        """
        for salt in self.refinery.as_list:
            found[str(salt.name)].append(
                ItemSource(
                    kind=SourceKind.Refinery,
                    named_by=SourceNamedBy.Kind,
                    origin="RefineryCostRepo",
                )
            )

    def _fishing(self, found: dict[str, list[ItemSource]]) -> None:
        """Every fish a pool holds, and the card fishing it can turn up.

        Two items per row and they are not the same kind of claim: the fish is
        what the pool is, and the card falls at ``card_chance``. Recording the
        card without its chance would read as a guarantee.

        The pool's id is kept as the reference and left unnamed. Nothing in the
        shipped data spells `MotherlodeFISH` out, and the pools are different
        places, so collapsing them would lose which spot a fish is in.
        """
        for entry in self.fishing.as_list:
            if str(entry.fish):
                found[str(entry.fish)].append(
                    ItemSource(
                        kind=SourceKind.Drop,
                        reference=str(entry.pool),
                        origin="FishingPoolRepo",
                    )
                )
            if str(entry.card_drop):
                found[str(entry.card_drop)].append(
                    ItemSource(
                        kind=SourceKind.Drop,
                        reference=str(entry.pool),
                        origin="FishingPoolRepo",
                        chance=entry.card_chance,
                    )
                )

    def _weekly_shop(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything the weekly boss's shop sells.

        Only the ``Items`` half. The other half is interface skins, whose
        ``internal_name`` is not an item id at all, and taking the whole table
        would source twelve items that do not exist.
        """
        for row in self.weekly.as_list if self.weekly else []:
            if str(row.section) != WEEKLY_ITEMS or not str(row.internal_name):
                continue
            found[str(row.internal_name)].append(
                ItemSource(
                    kind=SourceKind.WeeklyShop,
                    reference=str(row.name),
                    name=str(row.name),
                    named_by=SourceNamedBy.Row,
                    origin="WeeklyBossShopRepo",
                )
            )

    def _task_shop(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything a world's task shop hands over for its tokens.

        Referenced by the shop's position and named by the world it stands in.
        The description line is not an identifier: it is a sentence of the game's
        own bonus text, markers and all, and two shops can write the same one.
        """
        for row in self.task_shop.as_list:
            if not str(row.reward):
                continue
            name, named_by = self._world(int(row.shop))
            found[str(row.reward)].append(
                ItemSource(
                    kind=SourceKind.TaskUnlock,
                    reference=str(row.shop),
                    name=name,
                    named_by=named_by,
                    origin="TaskShopUpgradeRepo",
                )
            )

    def _code(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything the game's code hands over where no table describes it.

        Two kinds come out of one route. A grant inside a ``bun_*`` guard is part
        of a purchasable bundle and takes the bundle's id as its reference;
        everything else is `Code`.

        **A `Code` source never carries the handler.** The symbol it was compiled
        into -- ``scripts.ActorEvents_1._event_KILL`` -- tells a reader nothing
        they can act on, so what is shown is what somebody worked the handler out
        to be: "Dungeons", "Trapping", "Killing a monster". `ItemCodeGrantRepo` keeps
        the symbol against the same item, so the claim is still followed back in
        one hop, and ``origin`` says which repository to open.

        A handler nobody has established stays nameless and is counted. A
        bundle's id is not the same thing as a handler: ``bun_r`` is the game's
        own name for something it sells, so it is kept, unnamed, because nothing
        in the shipped data says what it holds -- its own artwork included.
        """
        names = self._handler_names()
        for entry in self.code.as_list:
            replaced = tuple(
                REPLACES[one.kind] for one in found.get(str(entry.item), []) if one.kind in REPLACES
            )
            for grant in entry.grants:
                if replaced and str(grant.reference).startswith(replaced):
                    continue
                bundle = str(grant.bundle) if grant.bundle else ""
                name, named_by = names.get(
                    str(grant.reference), ("", SourceNamedBy.Unnamed)
                )
                found[str(entry.item)].append(
                    ItemSource(
                        kind=SourceKind.Bundle if bundle else SourceKind.Code,
                        reference=bundle,
                        name="" if bundle else name,
                        named_by=SourceNamedBy.Unnamed if bundle else named_by,
                        origin="ItemCodeGrantRepo",
                        quantity=grant.quantity,
                        runtime=grant.runtime,
                    )
                )

    def _item(self, item: str) -> tuple[str, SourceNamedBy]:
        """An item's display name, for a source that is an item: a box, an item used."""
        name = self.names.resolved(NameSource.ITEM, item)
        return (name, SourceNamedBy.Item) if name else ("", SourceNamedBy.Unnamed)

    def _timely(self, found: dict[str, list[ItemSource]]) -> None:
        """Every event box, event minigame and Limited Specials period that gave an item.

        `TimelySourceRepo` reads every edition from the build that ran it; a
        source the current build no longer gives is kept, marked unavailable,
        with the editions or periods it ran in.
        """
        for row in self.timely.as_list:
            if row.kind is SourceKind.EventBox:
                name, named_by = self._item(row.reference)
            elif row.name:
                name, named_by = row.name, SourceNamedBy.Row
            else:
                name, named_by = "", SourceNamedBy.Kind
            found[row.item].append(
                ItemSource(
                    kind=row.kind,
                    reference=row.reference,
                    name=name,
                    named_by=named_by,
                    origin="TimelySourceRepo",
                    quantity=row.quantity,
                    chance=row.chance,
                    when=list(row.when),
                    available=row.available,
                    runtime=row.runtime,
                )
            )

    def _item_uses(self, found: dict[str, list[ItemSource]]) -> None:
        """Every item another item gives when used: the Gem Envelope's gems, the
        Skeleton Key's prizes.

        An outcome behind a state test holds its chance only while the test
        holds, so it keeps no chance; a quantity the code computes keeps none.
        """
        for outcome in self.uses.as_list:
            if outcome.item is None:
                continue
            name, named_by = self._item(outcome.used)
            found[str(outcome.item)].append(
                ItemSource(
                    kind=SourceKind.ItemUse,
                    reference=outcome.used,
                    name=name,
                    named_by=named_by,
                    origin="ItemUseOutcomeRepo",
                    quantity=outcome.quantity,
                    chance=None if outcome.states else outcome.chance,
                )
            )

    def _random_events(self, found: dict[str, list[ItemSource]]) -> None:
        """Every unique drop of a random event's boss, at 1 in its odds."""
        for reward in self.random_events.as_list if self.random_events else []:
            name, named_by = self._monster(reward.boss)
            found[reward.item].append(
                ItemSource(
                    kind=SourceKind.RandomEvent,
                    reference=reward.boss,
                    name=name,
                    named_by=named_by,
                    origin="RandomEventRewardRepo",
                    chance=1 / float(reward.one_in) if float(reward.one_in) else None,
                )
            )

    def _recipes(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything the anvil can craft."""
        for recipe in self.recipes.as_list:
            found[str(recipe.internal_name)].append(
                ItemSource(
                    kind=SourceKind.Recipe,
                    named_by=SourceNamedBy.Kind,
                    origin="AnvilRecipeRepo",
                    quantity=recipe.craft_number,
                )
            )

    def _anvil(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything the anvil produces over time."""
        for produce in self.anvil.as_list:
            found[str(produce.item)].append(
                ItemSource(
                    kind=SourceKind.AnvilProduce,
                    named_by=SourceNamedBy.Kind,
                    origin="AnvilProductionRepo",
                )
            )

    def _shops(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything any of the four shops sells.

        A vendor is named by the map it stands on; the gem shop names its own
        entries; the two token shops are one shop each, so the kind is the whole
        answer and there is no second thing to reference.
        """
        for shop in self.vendors.as_list:
            name, named_by = self._map(str(shop.map_index))
            for stocked in shop.stock:
                found[str(stocked.item)].append(
                    ItemSource(
                        kind=SourceKind.Vendor,
                        reference=str(shop.map_index),
                        name=name,
                        named_by=named_by,
                        origin="VendorRepo",
                        quantity=stocked.quantity,
                    )
                )
        for purchase in self.gems.as_list:
            if str(purchase.item).strip().lower() in placeholder_names():
                continue
            found[str(purchase.item)].append(
                ItemSource(
                    kind=SourceKind.GemShop,
                    origin="GemShopItemRepo",
                    name=str(purchase.shop_name),
                    named_by=SourceNamedBy.Row,
                    quantity=purchase.quantity,
                )
            )
        for row in self.flurbo.as_list if self.flurbo else []:
            item = str(row.int_id or "")
            if item:
                found[item].append(
                    ItemSource(
                        kind=SourceKind.FlurboShop,
                        named_by=SourceNamedBy.Kind,
                        origin="DungeonFlurboShopRepo",
                    )
                )
        # A skull offer's `reward_id` is a pattern where it holds `#`; its
        # rewards are the items the purchase can drop, the pattern rolled out.
        for offer in self.skulls.as_list if self.skulls else []:
            for reward in offer.rewards:
                found[reward.item].append(
                    ItemSource(
                        kind=SourceKind.SkullShop,
                        named_by=SourceNamedBy.Kind,
                        origin="KillroySkullShopRepo",
                        quantity=offer.quantity,
                    )
                )

    def _quests(self, found: dict[str, list[ItemSource]]) -> None:
        """Every *item* an NPC hands over for finishing a quest.

        A quest also pays experience, coins, a recipe and a talent book. Those
        carry their kind (`reward_kind`) and are not items, so they are left out
        for the same reason the drop tables' links are.

        One NPC gives the same item for two different quests often enough to
        matter. The quest's own name is what tells those apart, so both rows stay.
        """
        for npc in self.quests.as_list if self.quests else []:
            for quest in npc.quests:
                for reward in quest.rewards:
                    if reward.kind is not ComponentKind.Item or not str(reward.item):
                        continue
                    found[str(reward.item)].append(
                        ItemSource(
                            kind=SourceKind.Quest,
                            reference=str(npc.name),
                            origin="NpcRepo",
                            name=str(quest.name or quest.internal_name),
                            named_by=SourceNamedBy.Row,
                            quantity=reward.quantity,
                        )
                    )

    def _post_office(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything a post office box pays out.

        The box's own name is both the reference and the name: the game writes
        `Alpine Suppliers` where every other table writes an id.
        """
        for box in self.post.as_list:
            for reward in box.rewards:
                found[str(reward.item)].append(
                    ItemSource(
                        kind=SourceKind.PostOffice,
                        reference=str(box.name),
                        name=str(box.name),
                        named_by=SourceNamedBy.Row,
                        origin="PostOfficeOrderRepo",
                        quantity=reward.base,
                    )
                )

    def _custom(self, found: dict[str, list[ItemSource]]) -> None:
        """Everything written down by hand, because the game does not say."""
        entries = load("custom_sources").get("source", [])
        if not entries:
            self.version.problem(
                "overrides/tables/custom_sources.toml holds no sources, so every event "
                "box, dungeon shop and contest prize is missing"
            )
        for entry in entries:
            for item in entry["items"]:
                found[str(item)].append(
                    ItemSource(
                        kind=SourceKind.Custom,
                        origin=CUSTOM_ORIGIN,
                        name=str(entry["name"]),
                        named_by=SourceNamedBy.Written,
                        page=str(entry.get("page", "")),
                    )
                )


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
