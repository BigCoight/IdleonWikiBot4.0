"""Sources the game hands over for doing something: quests, post office orders,
a random event's boss, and what the game's own code grants where no table
describes it.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.core.extract.event_boxes import INVENTORY
from idleonwikibot.core.extract.event_minigames import SCREEN
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.item.item_source import ItemSource

if TYPE_CHECKING:
    from idleonwikibot.repos.item.item_code_grant_repo import ItemCodeGrantRepo
    from idleonwikibot.repos.item.sources import Found, Namer
    from idleonwikibot.repos.misc.random_event_reward_repo import RandomEventRewardRepo
    from idleonwikibot.repos.npc.npc_repo import NpcRepo
    from idleonwikibot.repos.world2.post_office_order_repo import PostOfficeOrderRepo

#: The behaviour each named route reads, by the kinds it gives. A code grant
#: compiled into the same behaviour is the same hand-out, unnamed, and is
#: replaced where the named route gives the item.
REPLACES = {
    SourceKind.EventBox: f"{INVENTORY}.",
    SourceKind.ItemUse: f"{INVENTORY}.",
    SourceKind.EventMinigame: f"{SCREEN}.",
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

    Args:
        grants: The code grants.
        names: Every handler this build can name (`ItemSourceRepo` works them
            out), to the name and how it was arrived at.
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
