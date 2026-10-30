"""Sources the game hands over for doing something: quests, post office orders,
a random event's boss, an Arcade ball, a tier of the Idle Skilling Crossover,
the Level Up Gift bubble, and what the game's own code grants where no table
describes it.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from idleonwikibot.facts.events.event_boxes import INVENTORY
from idleonwikibot.facts.events.event_minigames import SCREEN_NAME
from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource

if TYPE_CHECKING:
    from idleonwikibot.facts.general.random_events.random_event_loot import (
        RandomEventLootRecord,
    )
    from idleonwikibot.facts.talents.away_candy_talent import AwayCandyTalentRecord
    from idleonwikibot.models.world_2.alchemy.alchemy_rules import AlchemyLevelUpGift
    from idleonwikibot.repos.events.birthday_gift_drop_facts import BirthdayGiftDropFacts
    from idleonwikibot.repos.events.crossover_reward_facts import CrossoverRewardFacts
    from idleonwikibot.repos.general.random_events.random_event_reward_repo import (
        RandomEventRewardRepo,
    )
    from idleonwikibot.repos.items.item_code_grant_repo import ItemCodeGrantRepo
    from idleonwikibot.repos.items.sources import Found, Namer
    from idleonwikibot.repos.npcs.npc_repo import NpcRepo
    from idleonwikibot.repos.talents.talent_repo import TalentRepo
    from idleonwikibot.repos.world_1.star_signs.star_sign_repo import StarSignRepo
    from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
        AlchemyBubbleRepo,
    )
    from idleonwikibot.repos.world_2.arcade.arcade_bucket_repo import ArcadeBucketRepo
    from idleonwikibot.repos.world_2.arcade.arcade_grant_facts import ArcadeGrantFacts
    from idleonwikibot.repos.world_2.arcade.arcade_odds_repo import ArcadeOddsRepo
    from idleonwikibot.repos.world_2.post_office.post_office_order_repo import (
        PostOfficeOrderRepo,
    )
    from idleonwikibot.repos.world_3.worship.worship_totem_repo import WorshipTotemRepo

#: The behaviour each named route reads, by the kinds it gives. A code grant
#: compiled into the same behaviour is the same hand-out, unnamed, and is
#: replaced where the named route gives the item.
REPLACES = {
    SourceKind.EventBox: f"{INVENTORY}.",
    SourceKind.ItemUse: f"{INVENTORY}.",
    SourceKind.EventMinigame: f"{SCREEN_NAME}.",
}


def quests(npcs: NpcRepo | None, found: Found) -> None:
    """Every *item* an NPC hands over for finishing a quest.

    A quest also pays experience, coins, a recipe and a talent book. Those
    carry their kind (`reward_kind`) and are not items, so they are left out
    for the same reason the drop tables' links are.

    One NPC gives the same item for two different quests often enough to
    matter. The quest's own name is what tells those apart, so both rows stay.
    """
    for npc in npcs.as_list if npcs else []:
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


def post_office(orders: PostOfficeOrderRepo, found: Found) -> None:
    """Everything a post office box pays out.

    The box's own name is both the reference and the name: the game writes
    `Alpine Suppliers` where every other table writes an id.
    """
    for box in orders.as_list:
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


def random_event_bosses(
    rewards: RandomEventRewardRepo | None, monster: Namer, found: Found
) -> None:
    """Every unique drop of a random event's boss, at 1 in its odds."""
    for reward in rewards.as_list if rewards else []:
        name, named_by = monster(reward.boss)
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


def code_grants(
    grants: ItemCodeGrantRepo,
    names: dict[str, tuple[str, SourceNamedBy]],
    places: dict[str, SourceKind],
    found: Found,
) -> None:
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

    Runs after the named routes: a grant compiled into a behaviour one of them
    reads (`REPLACES`) is that route's hand-out and is left out where the
    route gives the item.

    **A handler that is a place a reader can go publishes as that place.** A
    grant from a handler in ``places`` takes the place's kind (the gem shop's
    scene as `SourceKind.GemShop`, the dungeons' handlers as
    `SourceKind.Dungeon`) and is named by the kind; it is left out where that
    kind's own route already gives the item.

    Args:
        grants: The code grants.
        names: Every handler this build can name (`ItemSourceRepo` works them
            out), to the name and how it was arrived at.
        places: The named handlers that are places, to the kind they publish as.
        found: What the earlier routes found, filled further here.
    """
    for entry in grants.as_list:
        replaced = tuple(
            REPLACES[one.kind] for one in found.get(str(entry.item), []) if one.kind in REPLACES
        )
        for grant in entry.grants:
            if replaced and str(grant.reference).startswith(replaced):
                continue
            bundle = str(grant.bundle) if grant.bundle else ""
            name, named_by = names.get(str(grant.reference), ("", SourceNamedBy.Unnamed))
            place = None if bundle else places.get(str(grant.reference))
            if place is not None and any(
                one.kind is place and one.origin != "ItemCodeGrantRepo"
                for one in found.get(str(entry.item), [])
            ):
                continue
            if bundle:
                kind, name, named_by = SourceKind.Bundle, "", SourceNamedBy.Unnamed
            elif place is not None:
                kind, name, named_by = place, "", SourceNamedBy.Kind
            else:
                kind = SourceKind.Code
            found[str(entry.item)].append(
                ItemSource(
                    kind=kind,
                    reference=bundle,
                    name=name,
                    named_by=named_by,
                    origin="ItemCodeGrantRepo",
                    quantity=grant.quantity,
                    runtime=grant.runtime,
                )
            )


def arcade(odds: ArcadeOddsRepo, grants: ArcadeGrantFacts, buckets_held: ArcadeBucketRepo | None, found: Found) -> None:
    """Every item an Arcade ball can win, at its odds per ball launched.

    `ArcadeOddsRepo` holds a row per reward, split per item where the reward
    is one of several; a reward of one item is that item. A reward that gives
    no item (balls, currencies, a portal) has no source. The source is named
    after the buckets that grant it (`ArcadeBucketRepo`'s names, the
    wiki's: the game names none), in the buckets' order.
    """
    buckets: dict[str, list[str]] = {}
    for bucket in buckets_held.as_list if buckets_held is not None else []:
        for reward in bucket.rewards:
            if bucket.name and bucket.name not in buckets.setdefault(reward.reward, []):
                buckets[reward.reward].append(bucket.name)
    for row in odds.as_list:
        named = ", ".join(buckets.get(str(row.reward), []))
        grant = grants.get(str(row.reward))
        held = list(grant.items) if grant is not None else []
        if row.item:
            given = [one for one in held if str(one.item) == str(row.item)]
        else:
            given = held if len(held) == 1 else []
        for one in given:
            found[str(one.item)].append(
                ItemSource(
                    kind=SourceKind.Arcade,
                    reference=str(row.reward),
                    name=named,
                    named_by=SourceNamedBy.Written if named else SourceNamedBy.Kind,
                    origin="ArcadeOddsRepo",
                    chance=float(row.per_launch),
                    quantity=float(one.qty),
                )
            )


def crossover(tiers: CrossoverRewardFacts | None, found: Found) -> None:
    """Every item a tier of the Idle Skilling Crossover drops.

    Referenced by the tier. A drop repeated in a loop gives the loop's count
    times its quantity; a count or quantity the code computes gives none.
    """
    for tier in tiers.as_list if tiers else []:
        for drop in tier.drops:
            times = drop.times if drop.times_computed is None else None
            quantity = (
                float(drop.quantity) * float(times)
                if drop.quantity is not None and times is not None
                else None
            )
            found[str(drop.item)].append(
                ItemSource(
                    kind=SourceKind.Crossover,
                    reference=str(tier.tier),
                    named_by=SourceNamedBy.Kind,
                    origin="CrossoverRewardFacts",
                    quantity=quantity,
                )
            )


#: The bonus key of the bubble the Level Up Gift rolls for: the level-up
#: handler rolls a gift while ``R < AlchBubbles.LevelUpACTIVE / 100``.
GIFT_BUBBLE = "LevelUpACTIVE"


def level_up_gift(
    gift: AlchemyLevelUpGift, bubbles: AlchemyBubbleRepo, found: Found
) -> None:
    """Every item the Level Up Gift bubble can drop, named by the bubble.

    The reference is the bubble's cauldron, which is where a reader finds it.

    **No chance is stated.** A band's range starts where the band below it
    ends, but a band behind a condition (a class level, a skill, a stamp not
    yet found, the gifts given today) hands its range to the next band when the
    condition fails, so every band's odds move with the player's state.
    """
    bubble = next(
        (one for one in bubbles.as_list if str(one.bonus_key) == GIFT_BUBBLE), None
    )
    if bubble is None:
        return
    items: list[str] = []

    def walk(bands: list[Any]) -> None:
        for band in bands:
            items.extend(str(one) for one in band.items)
            items.extend(str(one) for one in band.otherwise or [])
            walk(band.bands or [])

    walk(gift.bands)
    items.append(str(gift.also))
    for item in dict.fromkeys(items):
        found[item].append(
            ItemSource(
                kind=SourceKind.Bubble,
                reference=str(bubble.cauldron),
                name=str(bubble.name),
                named_by=SourceNamedBy.Row,
                origin="AlchemyLevelUpGiftFacts",
            )
        )


def random_event_loot(loot: RandomEventLootRecord, item: Namer, found: Found) -> None:
    """What a random event's boss drops besides its unique items, per kill, from
    the ``random_event_loot`` code fact. A drop that starts in a later world says
    so in its ``condition``; a statue's chance depends on how many statues the
    map allows and is left out. An id that names no item is left out."""
    rows = [(one.item, one.chance, one.quantity, one.world) for one in loot.drops]
    for family in loot.families:
        for at in range(1, family.high + 1):
            rows.append((f"{family.family}{at}", None, None, (at - 1) // family.per_world + 1))
    for given, chance, quantity, world in rows:
        if not item(given)[0]:
            continue
        found[given].append(
            ItemSource(
                kind=SourceKind.RandomEvent,
                named_by=SourceNamedBy.Kind,
                origin="random_event_loot",
                chance=chance,
                quantity=float(quantity) if quantity is not None else None,
                condition=f"World {world}+" if world > 1 else "",
            )
        )


#: What the game names a totem's Soul: ``"Soul" + (1 + totem)``, the totem
#: being `WorshipStuff("TrialType", map)` of the map the battle is on.
SOUL = "Soul"


def worship(totems: WorshipTotemRepo, map_name: Namer, item: Namer, found: Found) -> None:
    """The Soul each Worship totem battle rewards, named by the totem's map.

    The battle's reward is ``DropSomething("Soul" + (1 + totem), ...)``, the
    totem the map's own; how many is the battle's score and carries no
    quantity.

    **A Soul is a monster too, and its drop list is the battle's.** The game
    defines each Soul as a monster of the Soul's name whose drops are the Soul
    at 100% (and its card); the monster routes read that list as a drop.
    Those rows are the battle's, so they are taken over here: they become
    `SourceKind.Worship`, named by the totem's map, chance and quantity kept,
    and no second row is added. Runs after `drops.monster_drops`.
    """
    for totem in totems.as_list:
        soul = f"{SOUL}{int(totem.index) + 1}"
        name, named_by = map_name(str(totem.map_index))
        shown = item(soul)[0]
        monsters = {
            one.reference
            for one in found.get(soul, [])
            if one.kind is SourceKind.Drop and one.origin == "MonsterDropRepo" and shown and one.name == shown
        }
        if monsters:
            for sources in found.values():
                for at, one in enumerate(sources):
                    if one.kind is SourceKind.Drop and one.reference in monsters:
                        sources[at] = one.model_copy(
                            update={"kind": SourceKind.Worship, "name": name, "named_by": named_by}
                        )
            continue
        found[soul].append(
            ItemSource(
                kind=SourceKind.Worship,
                reference=str(totem.index),
                name=name,
                named_by=named_by,
                origin="WorshipTotemRepo",
            )
        )


def birthday_gift(gifts: BirthdayGiftDropFacts, talents: TalentRepo, item: Namer, found: Found) -> None:
    """What the It's Your Birthday! talent drops, named by the talent, at its band's chance."""
    for gift in gifts.as_list:
        talent = talents.get(str(gift.talent))
        if talent is None or not item(gift.item)[0]:
            continue
        found[gift.item].append(
            ItemSource(
                kind=SourceKind.Talent,
                name=str(talent.name),
                named_by=SourceNamedBy.Row,
                origin="BirthdayGiftDropFacts",
                chance=float(gift.chance),
            )
        )


def away_candy_talent(candy: AwayCandyTalentRecord, talents: TalentRepo, item: Namer, found: Found) -> None:
    """The Time Candy a talent drops on an AFK claim, named by the talent. The
    chances move with the hours away and are left out."""
    talent = talents.get(str(candy.talent))
    if talent is None:
        return
    for given in candy.items:
        if item(given)[0]:
            found[given].append(
                ItemSource(
                    kind=SourceKind.Talent,
                    name=str(talent.name),
                    named_by=SourceNamedBy.Row,
                    origin="away_candy_talent",
                )
            )


def star_sign_drops(signs: StarSignRepo, item: Namer, found: Found) -> None:
    """What a star sign's bonus rolls for, named by the sign: a candy on an AFK
    claim (its chance moves with the sign's bonus and is left out) and an item
    on a kill, one time in the sign's count."""
    for key, sign in signs.items():
        drops: list[tuple[str, float | None]] = [(given, None) for given, _share in sign.candy]
        if sign.drop_item and sign.drop_one_in:
            drops.append((sign.drop_item, 1 / int(sign.drop_one_in)))
        for given, chance in drops:
            if item(given)[0]:
                found[given].append(
                    ItemSource(
                        kind=SourceKind.StarSign,
                        name=key,
                        named_by=SourceNamedBy.Row,
                        origin="StarSignRepo",
                        chance=chance,
                    )
                )
