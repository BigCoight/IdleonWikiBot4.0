"""Where every item comes from, gathered from every table that gives one out.

This is the largest join in the project -- sixteen repositories -- and it is the
one `ItemRepo` waits on. Each route below reads a repository that is already
built and turns "this table gives out that item" into a row on the item.

**A reference to an item is not a source of it.** Forty-nine repositories name an
item id and half of them are saying something else entirely: that it has a
picture, a slab position, a set. Which is which is written down in
`overrides/names/item_routes.toml`, and a route added here without an entry there
is a route nobody has decided about.

**A route that cannot run is reported, not skipped.** An item with no sources is
an ordinary thing -- most items have none -- but a whole route going quiet is
not, and the difference is invisible in the output unless it is said.
"""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.drop_kind import DropKind
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.item.source import ItemSources, Source
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.dungeons.flurbo_shop_repo import FlurboShopRepo
from idleonwikibot.repos.enemy.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemy.enemy_table_repo import EnemyTableRepo
from idleonwikibot.repos.enemy.sub_table_repo import SubTableRepo
from idleonwikibot.repos.item.anvil_repo import AnvilRepo
from idleonwikibot.repos.item.code_grant_repo import CodeGrantRepo
from idleonwikibot.repos.item.recipe_repo import RecipeRepo
from idleonwikibot.repos.item.vendor_repo import VendorRepo
from idleonwikibot.repos.misc.gem_shop_repo import GemShopRepo
from idleonwikibot.repos.misc.skull_shop_repo import SkullShopRepo
from idleonwikibot.repos.misc.task_shop_desc_repo import TaskShopDescRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.overrides import load, placeholder_names
from idleonwikibot.repos.weeklyboss.weekly_shop_repo import WeeklyShopRepo
from idleonwikibot.repos.world2.fish_pool_repo import FishPoolRepo
from idleonwikibot.repos.world2.post_office_repo import PostOfficeRepo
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


class SourceRepo(Repository[ItemSources]):
    """Every item, with every place it comes from, keyed by internal name.

    An aggregator. Thirteen routes run: a monster's own drops and the shared
    drop tables it can roll onto, anvil recipes and anvil production, the
    refinery, the fishing pools, five kinds of shop, quest rewards, post office
    rewards, what the game's own code hands out, and the hand-written table for
    what the game says nowhere.

    **A repository may only be a route here if it has been decided to be one.**
    `overrides/names/item_routes.toml` holds the verdict for every repository
    that names an item and the reasoning behind it; most of them are *mentions*
    and mining them would source an item from its own artwork. Every source
    carries the ``origin`` it was read out of, so a wrong one is traced back to
    its route rather than argued about.

    Only items that come from *somewhere* get a row. `ItemRepo` carries the
    absence for the rest, which is where a reader looking up an item will be.
    """

    sections = ()
    category = "Item/Sources"
    names_from = NameSource.ITEM

    enemies: EnemyTableRepo
    recipes: RecipeRepo
    anvil: AnvilRepo
    vendors: VendorRepo
    gems: GemShopRepo
    flurbo: FlurboShopRepo
    skulls: SkullShopRepo
    quests: NpcRepo
    post: PostOfficeRepo
    tables: DropTableRepo
    sub_tables: SubTableRepo
    fishing: FishPoolRepo
    refinery: RefineryCostRepo
    weekly: WeeklyShopRepo
    task_shop: TaskShopDescRepo
    code: CodeGrantRepo

    def build(self) -> None:
        found: dict[str, list[Source]] = defaultdict(list)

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
            self.add(item, ItemSources(item=item, sources=found[item]))

    # ------------------------------------------------------------------
    # Routes
    # ------------------------------------------------------------------

    def _drops(self, found: dict[str, list[Source]]) -> None:
        """Every *item* a monster drops.

        A drop table also yields coins, a link to another table, and the codes
        for a recipe or a talent book -- 740 of the 1,782 drops on 1.20a. None of
        those is an item id, so keying on them would file a source under
        `DropTable14` and leave it looking like an item nobody has named. The
        drop's own `kind` says which is which.
        """
        for table in self.enemies.as_list:
            for drop in table.drops:
                if str(drop.kind) not in ITEM_DROPS:
                    continue
                found[str(drop.item)].append(
                    Source(
                        kind=SourceKind.Drop,
                        reference=str(table.monster),
                        origin="EnemyTableRepo",
                        quantity=drop.quantity,
                        chance=drop.chance,
                    )
                )

    def _drop_tables(self, found: dict[str, list[Source]]) -> None:
        """Every item a *shared* drop table gives, and the monsters that reach it.

        The route above reads a monster's own list, which is not all of them: a
        monster can roll onto a shared table and the table decides what falls.
        Both chances are multiplied through the chain, so the number reads as the
        odds of that monster dropping that item -- not the odds of the table
        dropping it once the monster has already rolled onto the table.

        **A table with no sources contributes nothing.** `DropTable14` is an item
        id to nobody, and keying on the table's own name would file a source
        under a monster that does not exist.
        """
        for name, table in self.tables.items():
            reaching = self.sub_tables.get(name)
            if reaching is None:
                continue
            for drop in table.drops:
                if str(drop.kind) not in ITEM_DROPS:
                    continue
                for source in reaching.sources:
                    found[str(drop.item)].append(
                        Source(
                            kind=SourceKind.Drop,
                            reference=str(source.name),
                            origin="DropTableRepo",
                            quantity=float(source.quantity) * float(drop.quantity),
                            chance=float(source.chance) * float(drop.chance),
                        )
                    )

    def _refinery(self, found: dict[str, list[Source]]) -> None:
        """Every salt the refinery makes.

        The row is keyed by what comes out; ``cost`` is what goes in, and belongs
        to `UsesRepo` rather than here.
        """
        for salt in self.refinery.as_list:
            found[str(salt.name)].append(
                Source(
                    kind=SourceKind.Refinery,
                    reference=str(salt.name),
                    origin="RefineryCostRepo",
                )
            )

    def _fishing(self, found: dict[str, list[Source]]) -> None:
        """Every fish a pool holds, and the card fishing it can turn up.

        Two items per row and they are not the same kind of claim: the fish is
        what the pool is, and the card falls at ``card_chance``. Recording the
        card without its chance would read as a guarantee.
        """
        for entry in self.fishing.as_list:
            if str(entry.fish):
                found[str(entry.fish)].append(
                    Source(
                        kind=SourceKind.Drop,
                        reference=str(entry.pool),
                        origin="FishPoolRepo",
                    )
                )
            if str(entry.card_drop):
                found[str(entry.card_drop)].append(
                    Source(
                        kind=SourceKind.Drop,
                        reference=str(entry.pool),
                        origin="FishPoolRepo",
                        chance=entry.card_chance,
                    )
                )

    def _weekly_shop(self, found: dict[str, list[Source]]) -> None:
        """Everything the weekly boss's shop sells.

        Only the ``Items`` half. The other half is interface skins, whose
        ``internal_name`` is not an item id at all, and taking the whole table
        would source twelve items that do not exist.
        """
        for row in self.weekly.as_list:
            if str(row.section) != WEEKLY_ITEMS or not str(row.internal_name):
                continue
            found[str(row.internal_name)].append(
                Source(
                    kind=SourceKind.WeeklyShop,
                    reference=str(row.name),
                    origin="WeeklyShopRepo",
                )
            )

    def _task_shop(self, found: dict[str, list[Source]]) -> None:
        """Everything a world's task shop hands over for its tokens."""
        for row in self.task_shop.as_list:
            if not str(row.reward):
                continue
            found[str(row.reward)].append(
                Source(
                    kind=SourceKind.TaskUnlock,
                    reference=str(row.description_1),
                    origin="TaskShopDescRepo",
                )
            )

    def _code(self, found: dict[str, list[Source]]) -> None:
        """Everything the game's code hands over where no table describes it.

        Two kinds come out of one route. A grant inside a ``bun_*`` guard is part
        of a purchasable bundle and takes the bundle's id as its reference;
        everything else is `Code`, referenced by the script and handler it is
        compiled into so the claim can be followed back to the call.
        """
        for entry in self.code.as_list:
            for grant in entry.grants:
                found[str(entry.item)].append(
                    Source(
                        kind=SourceKind.Bundle if grant.bundle else SourceKind.Code,
                        reference=str(grant.reference),
                        origin="CodeGrantRepo",
                        quantity=grant.quantity,
                        runtime=grant.runtime,
                    )
                )

    def _recipes(self, found: dict[str, list[Source]]) -> None:
        """Everything the anvil can craft."""
        for recipe in self.recipes.as_list:
            found[str(recipe.internal_name)].append(
                Source(
                    kind=SourceKind.Recipe,
                    reference=str(recipe.internal_name),
                    origin="RecipeRepo",
                    quantity=recipe.craft_number,
                )
            )

    def _anvil(self, found: dict[str, list[Source]]) -> None:
        """Everything the anvil produces over time."""
        for produce in self.anvil.as_list:
            found[str(produce.item)].append(
                Source(
                    kind=SourceKind.AnvilProduce,
                    reference=str(produce.item),
                    origin="AnvilRepo",
                )
            )

    def _shops(self, found: dict[str, list[Source]]) -> None:
        """Everything any of the four shops sells."""
        for shop in self.vendors.as_list:
            for stocked in shop.stock:
                found[str(stocked.item)].append(
                    Source(
                        kind=SourceKind.Vendor,
                        reference=str(shop.map_index),
                        origin="VendorRepo",
                        quantity=stocked.quantity,
                    )
                )
        for purchase in self.gems.as_list:
            if str(purchase.item).strip().lower() in placeholder_names():
                continue
            found[str(purchase.item)].append(
                Source(
                    kind=SourceKind.GemShop,
                    reference=str(purchase.item),
                    origin="GemShopRepo",
                    name=str(purchase.shop_name),
                    quantity=purchase.quantity,
                )
            )
        # The two token shops name what they give in different columns:
        # `int_id` on a Flurbo row, `reward_id` on a skull one.
        for kind, rows, field, origin in (
            (SourceKind.FlurboShop, self.flurbo.as_list, "int_id", "FlurboShopRepo"),
            (SourceKind.SkullShop, self.skulls.as_list, "reward_id", "SkullShopRepo"),
        ):
            for row in rows:
                item = str(getattr(row, field, "") or "")
                if not item:
                    continue
                found[item].append(
                    Source(
                        kind=kind,
                        reference=item,
                        origin=origin,
                        quantity=getattr(row, "qty", None),
                    )
                )

    def _quests(self, found: dict[str, list[Source]]) -> None:
        """Every *item* an NPC hands over for finishing a quest.

        A quest also pays experience, coins, a recipe and a talent book. Those
        carry their kind (`reward_kind`) and are not items, so they are left out
        for the same reason the drop tables' links are.
        """
        for npc in self.quests.as_list:
            for quest in npc.quests:
                for reward in quest.rewards:
                    if reward.kind is not ComponentKind.Item or not str(reward.item):
                        continue
                    found[str(reward.item)].append(
                        Source(
                            kind=SourceKind.Quest,
                            reference=str(npc.name),
                            origin="NpcRepo",
                            name=str(quest.name or quest.internal_name),
                            quantity=reward.quantity,
                        )
                    )

    def _post_office(self, found: dict[str, list[Source]]) -> None:
        """Everything a post office box pays out."""
        for box in self.post.as_list:
            for reward in box.rewards:
                found[str(reward.item)].append(
                    Source(
                        kind=SourceKind.PostOffice,
                        reference=str(box.name),
                        origin="PostOfficeRepo",
                        quantity=reward.base,
                    )
                )

    def _custom(self, found: dict[str, list[Source]]) -> None:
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
                    Source(
                        kind=SourceKind.Custom,
                        reference=str(item),
                        origin=CUSTOM_ORIGIN,
                        name=str(entry["name"]),
                        page=str(entry.get("page", "")),
                    )
                )
