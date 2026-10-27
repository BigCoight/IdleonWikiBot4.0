"""Sources that are bought: the map vendors, the Gem Shop, the Flurbo and Skull
shops, the weekly boss's shop, the task shops and Alchemy's Liquid Shop.

A vendor is named by the map it stands on and the Gem Shop names its own
entries. The token shops are one shop each, so the kind is the whole answer and
there is no second thing to reference.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.repos._core.overrides import load, placeholder_names

if TYPE_CHECKING:
    from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
    from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
        TaskShopUpgradeRepo,
    )
    from idleonwikibot.repos.items.sources import Found, Namer
    from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo
    from idleonwikibot.repos.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop_repo import (
        DungeonFlurboShopRepo,
    )
    from idleonwikibot.repos.world_1.dungeons.keychains.dungeon_keychain_bonus_repo import (
        DungeonKeychainBonusRepo,
    )
    from idleonwikibot.repos.world_2.alchemy.alchemy_liquid_shop_cost_repo import (
        AlchemyLiquidShopCostRepo,
    )
    from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts import (
        AlchemyShopRewardFacts,
    )
    from idleonwikibot.repos.world_2.killroy.skull_shop.killroy_skull_shop_repo import (
        KillroySkullShopRepo,
    )
    from idleonwikibot.repos.world_2.weekly_battles.weekly_boss_shop_repo import (
        WeeklyBossShopRepo,
    )

#: The weekly boss shop's two halves. Only the second sells items -- the first is
#: interface skins whose `internal_name` is `UImain_a` and not an item at all --
#: and two of the second half's rows name a *family* (`FoodG`, `EquipmentStatues`)
#: rather than one item, which the item join drops for the same reason a computed
#: drop argument is refused.
WEEKLY_ITEMS = "Items"

#: The Gem Shop tab holding the current Limited Specials period.
LIMITED_TAB = "Limited Specials"


def vendors(shops: VendorRepo, map_name: Namer, found: Found) -> None:
    """Everything a map's vendor stocks, named by the map it stands on."""
    for shop in shops.as_list:
        name, named_by = map_name(str(shop.map_index))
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


def gem_shop(gems: GemShopItemRepo, found: Found) -> None:
    """Everything the Gem Shop sells, named by the shop's own title for it.

    A purchase whose item is a placeholder is a slot the game has not filled and
    sources nothing. **A purchase in the shop's Limited Specials tab is the
    current period's offer**, which `opened.timely` reads with every earlier
    period; where that route already gives the item, the tab's copy is left
    out. Runs after it. **An item the shop sells outside that tab is not a
    limited one**, whatever periods also offered it: its Limited Specials rows
    are dropped, or a list would mark a permanent item as time-limited.
    """
    for purchase in gems.as_list:
        item = str(purchase.item)
        if item.strip().lower() in placeholder_names():
            continue
        held = found.get(item, [])
        if str(purchase.section) == LIMITED_TAB:
            if any(one.kind is SourceKind.LimitedSpecial for one in held):
                continue
        elif held:
            held[:] = [one for one in held if one.kind is not SourceKind.LimitedSpecial]
        found[item].append(
            ItemSource(
                kind=SourceKind.GemShop,
                origin="GemShopItemRepo",
                name=str(purchase.shop_name),
                named_by=SourceNamedBy.Row,
                quantity=purchase.quantity,
            )
        )


def flurbo_shop(
    flurbo: DungeonFlurboShopRepo | None,
    keychains: DungeonKeychainBonusRepo | None,
    tiers: dict[int, int],
    found: Found,
) -> None:
    """Everything the dungeons' Flurbo Shop sells. None on a build without it.

    **A keychain row is not an item.** The rows ``tiers`` names (the
    ``flurbo_keychains`` code fact: ``Key0`` to ``Key3``, row to tier) give a
    keychain drawn from a tier, every keychain of the tier equally likely; their
    ids happen to spell dungeon keys (``Key1`` is the Forest Villa Key), which
    the shop never sells. Every other row gives the item its id names.
    """
    members: dict[int, list[str]] = {}
    for keychain in keychains.as_list if keychains else []:
        if keychain.tier is not None:
            members.setdefault(int(keychain.tier), []).append(str(keychain.name))
    for index, row in enumerate(flurbo.as_list if flurbo else []):
        if index in tiers:
            drawn = members.get(tiers[index], [])
            for drawn_one in drawn:
                found[drawn_one].append(
                    ItemSource(
                        kind=SourceKind.FlurboShop,
                        reference=str(row.int_id or ""),
                        name=str(row.display_name),
                        named_by=SourceNamedBy.Row,
                        origin="DungeonFlurboShopRepo",
                        chance=1 / len(drawn),
                    )
                )
            continue
        item = str(row.int_id or "")
        if item:
            found[item].append(
                ItemSource(
                    kind=SourceKind.FlurboShop,
                    named_by=SourceNamedBy.Kind,
                    origin="DungeonFlurboShopRepo",
                )
            )


def skull_shop(skulls: KillroySkullShopRepo | None, found: Found) -> None:
    """Every item a Skull Shop offer can drop.

    An offer's `reward_id` is a pattern where it holds `#`; its rewards are the
    items the purchase can drop, the pattern rolled out.
    """
    for offer in skulls.as_list if skulls else []:
        for reward in offer.rewards:
            found[reward.item].append(
                ItemSource(
                    kind=SourceKind.SkullShop,
                    named_by=SourceNamedBy.Kind,
                    origin="KillroySkullShopRepo",
                    quantity=offer.quantity,
                )
            )


def weekly_shop(weekly: WeeklyBossShopRepo | None, found: Found) -> None:
    """Everything the weekly boss's shop sells.

    Only the ``Items`` half. The other half is interface skins, whose
    ``internal_name`` is not an item id at all, and taking the whole table
    would source twelve items that do not exist.
    """
    for row in weekly.as_list if weekly else []:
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


def task_shop(shop_rows: TaskShopUpgradeRepo, world: Namer, found: Found) -> None:
    """Everything a world's task shop hands over for its tokens.

    Referenced by the shop's position and named by the world it stands in.
    The description line is not an identifier: it is a sentence of the game's
    own bonus text, markers and all, and two shops can write the same one.
    """
    for row in shop_rows.as_list:
        if not str(row.reward):
            continue
        name, named_by = world(str(row.shop))
        found[str(row.reward)].append(
            ItemSource(
                kind=SourceKind.TaskUnlock,
                reference=str(row.shop),
                name=name,
                named_by=named_by,
                origin="TaskShopUpgradeRepo",
            )
        )


def liquid_shop(
    rewards: AlchemyShopRewardFacts, purchases: AlchemyLiquidShopCostRepo, found: Found
) -> None:
    """Everything a Liquid Shop purchase gives, named by the shop's own title.

    A random purchase gives one item of its roll at that item's odds
    (`AlchemyShopReward.odds`); a fixed one gives its item, with its quantity
    where the code states one. A purchase that raises a bonus gives no item and
    has no reward row.
    """
    titles: dict[int, str] = {}
    for purchase in purchases.as_list:
        titles.setdefault(int(purchase.item), str(purchase.name))
    for reward in rewards.as_list:
        name = titles.get(int(reward.index), "")
        named_by = SourceNamedBy.Row if name else SourceNamedBy.Unnamed
        given = (
            [(item, chance, None) for item, chance in reward.odds()]
            if reward.steps
            else [(reward.item, None, reward.quantity)] if reward.item else []
        )
        for item, chance, quantity in given:
            found[str(item)].append(
                ItemSource(
                    kind=SourceKind.LiquidShop,
                    reference=str(reward.index),
                    name=name,
                    named_by=named_by,
                    origin="AlchemyShopRewardFacts",
                    chance=chance,
                    quantity=quantity,
                )
            )


def loot_dice(keychains: DungeonKeychainBonusRepo, item: Namer, found: Found) -> None:
    """Every keychain a dungeon's Loot Dice can give, named by the die.

    `overrides/tables/flurbo_keychains.toml`'s ``[[dice]]`` gives the tiers the
    dungeon screen's dice branches draw from; the tier depends on the run's
    progress and the roll, so no chance is stated.
    """
    for dice in load("flurbo_keychains").get("dice", []):
        name, named_by = item(str(dice["item"]))
        tiers = {int(tier) for tier in dice["tiers"]}
        for keychain in keychains.as_list:
            if keychain.tier is None or int(keychain.tier) not in tiers:
                continue
            found[str(keychain.name)].append(
                ItemSource(
                    kind=SourceKind.Dungeon,
                    reference=str(dice["item"]),
                    name=name,
                    named_by=named_by,
                    origin="DungeonKeychainBonusRepo",
                )
            )
