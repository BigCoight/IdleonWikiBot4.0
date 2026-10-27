"""Sources that are opened or used: event boxes, event minigames and the Limited
Specials (every edition and period), card packs, and what one item gives when
used.

A box, a pack and an item used are items themselves, so each is named by its item's
display name and links the page under that name.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource

if TYPE_CHECKING:
    from idleonwikibot.repos.cards.card_packs.card_pack_card_repo import CardPackCardRepo
    from idleonwikibot.repos.events.event_box_drop_repo import EventBoxDropRepo
    from idleonwikibot.repos.items.item_use_outcome_repo import ItemUseOutcomeRepo
    from idleonwikibot.repos.items.sources import Found, Namer
    from idleonwikibot.repos.items.timely_source_repo import TimelySourceRepo
    from idleonwikibot.repos.world_2.obols.obol_stack_repo import ObolStackRepo


def timely(rows: TimelySourceRepo, item: Namer, found: Found) -> None:
    """Every event box, event minigame and Limited Specials period that gave an item.

    `TimelySourceRepo` reads every edition from the build that ran it; a
    source the current build no longer gives is kept, marked unavailable,
    with the editions or periods it ran in.
    """
    for row in rows.as_list:
        if row.kind is SourceKind.EventBox:
            name, named_by = item(row.reference)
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


def item_uses(uses: ItemUseOutcomeRepo, item: Namer, found: Found) -> None:
    """Every item another item gives when used: the Gem Envelope's gems, the
    Skeleton Key's prizes.

    An outcome behind a state test holds its chance only while the test
    holds, so it keeps no chance; a quantity the code computes keeps none.
    """
    for outcome in uses.as_list:
        if outcome.item is None:
            continue
        name, named_by = item(outcome.used)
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


def card_packs(cards: CardPackCardRepo, item: Namer, found: Found) -> None:
    """Every card a card pack gives, at the odds of one pack giving it.

    `CardPackCardRepo` holds a new account's odds: at least one copy from one
    pack opened, over all its pulls. Named by the pack's item.
    """
    for card in cards.as_list:
        name, named_by = item(card.pack)
        found[card.item].append(
            ItemSource(
                kind=SourceKind.CardPack,
                reference=card.pack,
                name=name,
                named_by=named_by,
                origin="CardPackCardRepo",
                chance=card.chance,
                quantity=card.quantity,
            )
        )


def obol_stacks(stacks: ObolStackRepo, item: Namer, found: Found) -> None:
    """Every obol an obol stack gives when used, at the odds of one stack.

    An obol stack is an item used, so the source is `SourceKind.ItemUse`,
    named by the stack's item.
    """
    for obol in stacks.as_list:
        name, named_by = item(obol.stack)
        found[obol.item].append(
            ItemSource(
                kind=SourceKind.ItemUse,
                reference=obol.stack,
                name=name,
                named_by=named_by,
                origin="ObolStackRepo",
                chance=obol.chance,
                quantity=1,
            )
        )


def event_box_drops(drops: EventBoxDropRepo, found: Found) -> None:
    """The running event's box, and its tokens, as any monster drops them.

    `EventBoxDropRepo` reads the kill branch: while the event is on, a kill
    above the level floor drops the box at one in a number that grows with
    the character's level, so no chance is stated; each token drops once,
    while the player holds none.
    """
    for drop in drops.as_list:
        given = [str(drop.item)] if drop.item else []
        given += [str(token.item) for token in drop.tokens]
        for item in given:
            found[item].append(
                ItemSource(
                    kind=SourceKind.EventDrop,
                    named_by=SourceNamedBy.Kind,
                    origin="EventBoxDropRepo",
                    quantity=1,
                )
            )
