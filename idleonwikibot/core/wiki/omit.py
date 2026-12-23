"""Which of the pages this project writes are not for the wiki.

**Every page is written and only some are sent.** The export is what a person
reads and diffs, so it holds a file for everything the game registers; this
decides what reaches a public wiki, and it runs at upload rather than at export
for exactly that reason. A page on disk with no page on the wiki is the normal
case, not a fault.

The rules are the game's own categories wherever it has one -- an ore is not a
monster, a dungeon copy is not a thing a player owns -- and a hand-written list
of names where it has none. **The list is the part that goes stale**: every kind
this file has learned about (companions, the spelunking cards, the nests, the
newer events) arrives as a name nobody has typed yet, and a name is only ever
added when something is found on the wiki that should not be.

**Three of these are not the game's judgement but the wiki's.** A boss's page is
maintained by hand, so nothing here writes one; a monster that stands on no map
and sits in no walk order is not somewhere a player goes; and a thing whose page
title is a class name rather than a page title is a fault in this project's
naming, not a thing to publish.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.models.items.base_item import BaseItem
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.specific_item_repo import SpecificItemRepo

#: Things the game registers that are not things a page is about. Typed one at a
#: time, because the game marks none of them: `EXP` and `COIN` are counters, the
#: talent books and recipe slots name a slot rather than an item, and the rest
#: are rows the game ships and does not use.
NAMED = frozenset(
    {
        "EXP",
        "Blank",
        "LockedInvSpace",
        "COIN",
        "TalentBook1",
        "TalentBook2",
        "TalentBook3",
        "TalentBook4",
        "TalentBook5",
        "SmithingRecipes1",
        "SmithingRecipes2",
        "SmithingRecipes3",
        "SmithingRecipes4",
        "ExpSmith1",
        "Quest8",
        "EquipmentShirts8",
        "FoodHealth1d",
        "FoodHealth2d",
        "FoodHealth3d",
        "PremiumGem",
        "Quest49",
        "Spice9",
    }
)

#: Display names the game uses for a row it ships and does not mean.
PADDING = frozenset({"Filler", "FILLER", "Blank", "Error"})

#: Item kinds whose rows are not items a player has a page for.
NOT_AN_ITEM = frozenset({"Dungeon Evaporate", "Spice", "Sail Treasure"})

#: What the game calls a monster you fight. Anything else in the monster table
#: is a resource: an ore, a tree, a fish or a bug, which the wiki documents on
#: the skill's page rather than on one of its own.
MONSTER = "Monster"

#: The one AFK type a monster you fight has.
FIGHTING = "FIGHTING"

#: Marks a dungeon's copy of an overworld thing, in both tables.
DUNGEON = "Dung"


def for_item(internal: str, item: BaseItem | None) -> str | None:
    """Why this item is not for the wiki, or None where it is."""
    if DUNGEON in internal:
        return "a dungeon's own copy"
    if internal in NAMED:
        return "not a thing a page is about"
    if internal.startswith("Gem"):
        return "a gem"
    if item is None:
        return "the game says nothing about it"
    if str(item.display_name) in PADDING:
        return "padding the game ships"
    if str(item.type) in NOT_AN_ITEM:
        return f"a {item.type}, which is not an item"
    return None


def for_enemy(internal: str, enemy: Enemy | None) -> str | None:
    """Why this monster is not for the wiki, or None where it is.

    **A boss is left alone because a person maintains its page**, not because it
    is not a monster. That is the wiki's arrangement rather than the game's, and
    it is the one rule here that would be wrong to derive from the data.

    **Standing nowhere is what separates a companion from a monster.** A thing
    with no map and no place in the walk order is not somewhere a player goes --
    which catches the companions, the forges, the runes, the nests, the
    spelunking cards and the event monsters together, without any of them having
    to be named. It is also the rule that would hide a real monster the game has
    added and not yet placed, and that is the cost of it.
    """
    if DUNGEON in internal:
        return "a dungeon's own copy"
    if internal in NAMED:
        return "not a thing a page is about"
    if internal.startswith("Gem"):
        return "a gem"
    if enemy is None or enemy.details is None:
        return "the game says nothing about it"
    if enemy.boss is not None:
        return "a boss, whose page is maintained by hand"
    if enemy.map_data is None or enemy.navigation is None:
        return "stands on no map and in no walk order"
    if str(enemy.details.name) in PADDING:
        return "padding the game ships"
    if str(enemy.details.type) != MONSTER:
        return f"a {enemy.details.type}, gathered rather than fought"
    if str(enemy.details.afk_type).upper() != FIGHTING:
        return f"not fought ({enemy.details.afk_type})"
    return None


def items_off(source: Source) -> frozenset[str]:
    """The items not for the wiki (:func:`for_item`), by key."""
    specific = source.repo(SpecificItemRepo)
    return frozenset(key for key, _ in source.repo(ItemRepo).items() if for_item(key, specific.get(key)))


def reasons(source: Source) -> dict[str, str]:
    """Every page title that is not for the wiki, and why.

    Keyed by the title the page is filed under, because that is all the
    uploader has: it reads what the export wrote and never rebuilds a model.

    **A title two things claim is kept if either of them is for the wiki.** The
    page is written from one of them, and refusing it because the other is a
    dungeon copy would take down a page that is about the real thing.
    """
    found: dict[str, str] = {}
    keep: set[str] = set()
    specific = source.repo(SpecificItemRepo)
    for key, item in source.repo(ItemRepo).items():
        _record(found, keep, str(item.display_name or key), for_item(key, specific.get(key)))
    for key, enemy in source.repo(EnemyRepo).items():
        _record(found, keep, source.enemy_name(key), for_enemy(key, enemy))
    return {title: why for title, why in found.items() if title not in keep}


def _record(
    found: dict[str, str], keep: set[str], title: str, why: str | None
) -> None:
    if why is None:
        keep.add(title)
        return
    found.setdefault(title, why)
