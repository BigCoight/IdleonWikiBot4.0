"""Sources that fall or are gathered: a monster's own drops, the shared tables it
rolls onto, the fishing pools, the harvesting nodes and the traps.

**A reference to a monster is named, or the gap is admitted.** Five references
in the drop tables are tables rather than monsters -- a boss's shared list, the
giant-mob mechanic, two extra tree nodes -- and nothing in the game names them
as monsters. Their drops are real and are kept, unnamed, rather than named after
the monster whose list they most resemble.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING

from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.items.item_source import ItemSource

if TYPE_CHECKING:
    from idleonwikibot.models.cards.card_choice import CardChoicesRecord
    from idleonwikibot.models.world_6.royal_armory.royal_parchment_drops import (
        RoyalParchmentDrops,
    )
    from idleonwikibot.repos.cards.card_repo import CardRepo
    from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
    from idleonwikibot.repos.enemies.drop_table_source_repo import DropTableSourceRepo
    from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
    from idleonwikibot.repos.general.skills.skilling_node_repo import SkillingNodeRepo
    from idleonwikibot.repos.items.sources import Found, Namer
    from idleonwikibot.repos.world_1.dungeons.dungeon_kill_facts import DungeonKillFacts
    from idleonwikibot.repos.world_2.fishing.fishing_pool_repo import FishingPoolRepo
    from idleonwikibot.repos.world_3.trapping.trapping_critter_repo import (
        TrappingCritterRepo,
    )

#: The drop kinds that name an item. A card is an item -- `CardsA0` is in the
#: item tables -- but a coin, a link to another table and the packed codes for a
#: recipe or a talent book are not.
ITEM_DROPS = frozenset({str(DropKind.Item), str(DropKind.Card)})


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
    return 1.0 - math.pow(1.0 - per_roll, rolls)


def monster_drops(enemies: MonsterDropRepo, monster: Namer, found: Found) -> None:
    """Every *item* a monster drops.

    A drop table also yields coins, a link to another table, and the codes
    for a recipe or a talent book -- 740 of the 1,782 drops on 1.20a. None of
    those is an item id, so keying on them would file a source under
    `DropTable14` and leave it looking like an item nobody has named. The
    drop's own `kind` says which is which.
    """
    for table in enemies.as_list:
        name, named_by = monster(str(table.monster))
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


def shared_drops(
    tables: DropTableRepo, sub_tables: DropTableSourceRepo, monster: Namer, found: Found
) -> None:
    """Every item a *shared* drop table gives, and the monsters that reach it.

    `monster_drops` reads a monster's own list, which is not all of them: a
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
    for name, table in tables.items():
        reaching = sub_tables.get(name)
        if reaching is None:
            continue
        for drop in table.drops:
            if str(drop.kind) not in ITEM_DROPS:
                continue
            for source in reaching.sources:
                shown, named_by = monster(str(source.name))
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


def fishing(pools: FishingPoolRepo, found: Found) -> None:
    """Every fish a pool holds, and the card fishing it can turn up.

    Two items per row and they are not the same kind of claim: the fish is
    what the pool is, and the card falls at ``card_chance``. Recording the
    card without its chance would read as a guarantee.

    The pool's id is kept as the reference and left unnamed. Nothing in the
    shipped data spells `MotherlodeFISH` out, and the pools are different
    places, so collapsing them would lose which spot a fish is in.
    """
    for entry in pools.as_list:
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


#: Each harvesting skill's ``afkType``, to the kind its nodes' yields are. A
#: Spelunking node's id names no item, so Spelunking has no entry.
HARVESTS = {
    "MINING": SourceKind.Mining,
    "CHOPPIN": SourceKind.Choppin,
    "CATCHING": SourceKind.Catching,
}

#: What the game appends to a critter's id for its shiny: opening a trap drops
#: ``PlacedTraps[..][3] + "A"`` at the shiny rate.
SHINY = "A"


def harvests(nodes: SkillingNodeRepo, item: Namer, found: Found) -> None:
    """The item each Mining, Choppin and Catching node yields when harvested.

    **A node yields the item its own id names.** A Mining hit creates the drop
    named by the node's animation, which is its id, and a Spelunking hit calls
    ``DropSomething(AFKtarget, ...)``; the drop tables never list it, so no
    other route has this row. A node whose id names no item yields nothing here.
    Named by the node; the yield per hit depends on efficiency and carries no
    chance.
    """
    for node in nodes.as_list:
        kind = HARVESTS.get(str(node.skill))
        if kind is None or not item(str(node.id))[0]:
            continue
        found[str(node.id)].append(
            ItemSource(
                kind=kind,
                reference=str(node.id),
                name=str(node.name),
                named_by=SourceNamedBy.Row,
                origin="SkillingNodeRepo",
            )
        )


def trapping(critters: TrappingCritterRepo, item: Namer, found: Found) -> None:
    """Every critter a trap catches, its shiny, and what the catch can drop.

    **A critter is a monster too, and its drop list is the trap's catch.** The
    game defines each critter as a monster of the same name (``CritterCard1`` is
    Froge) whose drops are the critter at 100% and its card; the monster
    routes read that list as a drop. Those rows are the trap's, so they are
    taken over here and become `SourceKind.Trapping`, chance and quantity kept,
    and no second row is added for the critter. A critter with no such monster
    gets a row of its own.

    Opening a trap also drops, at the shiny rate, the critter's id with
    `SHINY` appended; the rate moves with the trap and the player's bonuses
    and carries no chance. Named by the critter.

    Runs after `monster_drops`, whose rows it takes over.
    """
    for critter in critters.as_list:
        own, name = str(critter.internal_name), str(critter.display_name)
        monsters = {
            one.reference
            for one in found.get(own, [])
            if one.kind is SourceKind.Drop and one.origin == "MonsterDropRepo" and one.name == name
        }
        if monsters:
            for sources in found.values():
                for at, one in enumerate(sources):
                    if one.kind is SourceKind.Drop and one.reference in monsters:
                        sources[at] = one.model_copy(update={"kind": SourceKind.Trapping})
        for caught in ([] if monsters else [own]) + [own + SHINY]:
            if not item(caught)[0]:
                continue
            found[caught].append(
                ItemSource(
                    kind=SourceKind.Trapping,
                    reference=own,
                    name=name,
                    named_by=SourceNamedBy.Row,
                    origin="TrappingCritterRepo",
                )
            )


#: How the game names a dungeon in a source's reference: ``Dungeon`` and the
#: number `Dungon()` answers, as its own code writes ``DungAction("Dungeon3")``.
DUNGEON = "Dungeon"


def dungeon_kills(kills: DungeonKillFacts, cards: CardRepo, found: Found,
                  chances: dict[str, float] | None = None) -> None:
    """What a dungeon's kills drop, and each of its monsters' cards, by dungeon.

    `DungeonKillFacts` gives each dungeon's monsters and the items its branch of
    the kill function drops. A monster's card is the card `CardRepo` gives it,
    or a harder variant's: a variant is its monster's id with a number after it
    (``frogGR2``), and its card falls in the same dungeon. Referenced by the
    dungeon (``Dungeon1``) and unnamed: the game has no name for a dungeon
    beyond its number. A card's row carries the dungeon's card chance from
    ``chances`` (`CardDropChanceRepo.dungeon_chances`) where it has one.
    """
    by_monster: dict[str, list[str]] = {}
    for key, card in cards.items():
        by_monster.setdefault(str(card.monster), []).append(f"Cards{key}")
    for dungeon in kills.as_list:
        reference = f"{DUNGEON}{int(dungeon.dungeon)}"
        given = list(dungeon.items)
        for monster, held in by_monster.items():
            base = monster.rstrip("0123456789")
            if monster in dungeon.monsters or (base != monster and base in dungeon.monsters):
                given += held
        for item in dict.fromkeys(given):
            found[item].append(
                ItemSource(
                    kind=SourceKind.Dungeon,
                    reference=reference,
                    named_by=SourceNamedBy.Unnamed,
                    origin="DungeonKillFacts",
                    chance=(chances or {}).get(item),
                )
            )


def parchment_drops(rule: RoyalParchmentDrops, class_name: str, monster: Namer, found: Found) -> None:
    """The Parchment monster's two drops by the killer's class: the Royal
    Guardian's at its chance, every other class's on every kill."""
    name, named_by = monster(rule.monster)
    for item, quantity, chance, condition in (
        (rule.item, 1, rule.chance, class_name),
        (rule.other_item, rule.other_quantity, 1.0, "Other classes"),
    ):
        found[item].append(
            ItemSource(
                kind=SourceKind.Drop,
                reference=rule.monster,
                name=name,
                named_by=named_by,
                origin="RoyalParchmentDropsFacts",
                quantity=quantity,
                chance=chance,
                condition=condition,
            )
        )


#: The routes that take a critter's or a soul's own drop list over as theirs.
TAKEN_OVER = frozenset({SourceKind.Trapping, SourceKind.Worship})


def card_choices(choices: CardChoicesRecord, critters: list[tuple[str, str]], totems: list[tuple[int, str]],
                 held: frozenset[str], map_name: Namer, found: Found) -> None:
    """The card each trap gives for its critter, and each Worship battle for its totem.

    **A critter's or a soul's own drop list names a card the game never gives
    from it** (Sentient Cereal Card on most): a trap and a battle pick their
    card by the critter's number or the totem in a chain of their own
    (`CardChoicesRecord`). So the cards (``held``) `trapping` and
    `rewards.worship` took over from those lists are dropped, and each chain's
    card is added: a trap's named by its critter (its id and name), a battle's
    by its totem's map (the totem's index and its map's). The roll moves with
    the trap's time and the battle, and carries no chance.

    Runs after `trapping` and `rewards.worship`.
    """
    for card in held & found.keys():
        found[card] = [one for one in found[card] if not (one.kind in TAKEN_OVER and one.origin == "MonsterDropRepo")]
    for own, shown in critters:
        number = choices.trap.number_of(own)
        card = choices.trap.card(number) if number is not None else ""
        if card in held:
            found[card].append(ItemSource(kind=SourceKind.Trapping, reference=own, name=shown,
                                          named_by=SourceNamedBy.Row, origin="card_choices"))
    for totem, map_index in totems:
        card = choices.worship.card(totem)
        if card in held:
            name, named_by = map_name(map_index)
            found[card].append(ItemSource(kind=SourceKind.Worship, reference=str(totem), name=name,
                                          named_by=named_by, origin="card_choices"))
