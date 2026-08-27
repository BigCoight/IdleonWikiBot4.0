"""Where every item comes from, gathered from every table that gives one out.

This is the largest join in the project: 3.0's version was 347 lines over 16
repositories, and it is the one `ItemRepo` waits on. Each route below reads a
repository that is already built and turns "this table gives out that item" into
a row on the item.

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
from idleonwikibot.repos.dungeons.keychain_bonus_repo import KeychainBonusRepo
from idleonwikibot.repos.enemy.enemy_table_repo import EnemyTableRepo
from idleonwikibot.repos.item.anvil_repo import AnvilRepo
from idleonwikibot.repos.item.recipe_repo import RecipeRepo
from idleonwikibot.repos.item.vendor_repo import VendorRepo
from idleonwikibot.repos.misc.gem_shop_repo import GemShopRepo
from idleonwikibot.repos.misc.skull_shop_repo import SkullShopRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.overrides import load, placeholder_names
from idleonwikibot.repos.world2.post_office_repo import PostOfficeRepo

#: The drop kinds that name an item. A card is an item -- `CardsA0` is in the
#: item tables -- but a coin, a link to another table and the packed codes for a
#: recipe or a talent book are not.
ITEM_DROPS = frozenset({str(DropKind.Item), str(DropKind.Card)})


class SourceRepo(Repository[ItemSources]):
    """Every item, with every place it comes from, keyed by internal name.

    An aggregator in decision 56's sense. Ten routes run: monster drops, anvil
    recipes and anvil production, four kinds of shop, quest rewards, post office
    rewards, and the hand-written table for what the game does not say.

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
    keychains: KeychainBonusRepo

    def build(self) -> None:
        found: dict[str, list[Source]] = defaultdict(list)

        self._drops(found)
        self._recipes(found)
        self._anvil(found)
        self._shops(found)
        self._quests(found)
        self._post_office(found)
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
        drop's own `kind` says which is which (decision 111).
        """
        for table in self.enemies.as_list:
            for drop in table.drops:
                if str(drop.kind) not in ITEM_DROPS:
                    continue
                found[str(drop.item)].append(
                    Source(
                        kind=SourceKind.Drop,
                        reference=str(table.monster),
                        quantity=drop.quantity,
                        chance=drop.chance,
                    )
                )

    def _recipes(self, found: dict[str, list[Source]]) -> None:
        """Everything the anvil can craft."""
        for recipe in self.recipes.as_list:
            found[str(recipe.internal_name)].append(
                Source(
                    kind=SourceKind.Recipe,
                    reference=str(recipe.internal_name),
                    quantity=recipe.craft_number,
                )
            )

    def _anvil(self, found: dict[str, list[Source]]) -> None:
        """Everything the anvil produces over time."""
        for produce in self.anvil.as_list:
            found[str(produce.item)].append(
                Source(kind=SourceKind.AnvilProduce, reference=str(produce.item))
            )

    def _shops(self, found: dict[str, list[Source]]) -> None:
        """Everything any of the four shops sells."""
        for shop in self.vendors.as_list:
            for stocked in shop.stock:
                found[str(stocked.item)].append(
                    Source(
                        kind=SourceKind.Vendor,
                        reference=str(shop.map_index),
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
                    name=str(purchase.shop_name),
                    quantity=purchase.quantity,
                )
            )
        # The two token shops name what they give in different columns:
        # `int_id` on a Flurbo row, `reward_id` on a skull one.
        for kind, rows, field in (
            (SourceKind.FlurboShop, self.flurbo.as_list, "int_id"),
            (SourceKind.SkullShop, self.skulls.as_list, "reward_id"),
        ):
            for row in rows:
                item = str(getattr(row, field, "") or "")
                if not item:
                    continue
                found[item].append(
                    Source(
                        kind=kind,
                        reference=item,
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
                        quantity=reward.base,
                    )
                )

    def _custom(self, found: dict[str, list[Source]]) -> None:
        """Everything written down by hand, because the game does not say."""
        entries = load("custom_sources").get("source", [])
        if not entries:
            self.version.problem(
                "overrides/custom_sources.toml holds no sources, so every event "
                "box, dungeon shop and contest prize is missing"
            )
        for entry in entries:
            for item in entry["items"]:
                found[str(item)].append(
                    Source(
                        kind=SourceKind.Custom,
                        reference=str(item),
                        name=str(entry["name"]),
                        page=str(entry.get("page", "")),
                    )
                )
