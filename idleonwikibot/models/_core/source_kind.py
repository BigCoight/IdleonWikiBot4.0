"""What kind of place an item comes from."""

from __future__ import annotations

from enum import StrEnum


class SourceKind(StrEnum):
    """The routes by which an item reaches a player.

    One enum rather than seven `Source` subclasses differing only in the
    wikitext they render. It says the same thing and gives the
    site a real type instead of seven interfaces. Identical fields do not earn
    separate classes.
    """

    #: Dropped by a monster.
    Drop = "Drop"
    #: Crafted at the anvil.
    Recipe = "Recipe"
    #: Produced by the anvil over time.
    AnvilProduce = "AnvilProduce"
    #: Bought from a shop.
    Vendor = "Vendor"
    #: Bought from the gem shop.
    GemShop = "GemShop"
    #: Bought with Flurbos.
    FlurboShop = "FlurboShop"
    #: Bought with skulls.
    SkullShop = "SkullShop"
    #: Bought from the weekly boss's shop.
    WeeklyShop = "WeeklyShop"
    #: Part of a purchasable bundle, delivered by the server once.
    Bundle = "Bundle"
    #: Refined from other materials.
    Refinery = "Refinery"
    #: Given for finishing a quest.
    Quest = "Quest"
    #: Delivered by the post office.
    PostOffice = "PostOffice"
    #: Unlocked by completing a world's tasks.
    TaskUnlock = "TaskUnlock"
    #: A keychain bonus.
    Keychain = "Keychain"
    #: Handed over by the game's own code, where no table describes the route.
    #: The reference names the script and handler, so the claim can be followed
    #: back to the call rather than argued about.
    Code = "Code"
    #: Opened from an event box.
    EventBox = "EventBox"
    #: Won from an event's minigame.
    EventMinigame = "EventMinigame"
    #: Sold as one of the gem shop's Limited Specials.
    LimitedSpecial = "LimitedSpecial"
    #: Given by using another item.
    ItemUse = "ItemUse"
    #: Dropped by a random event's boss.
    RandomEvent = "RandomEvent"
    #: Pulled from a card pack.
    CardPack = "CardPack"
    #: Bought from Alchemy's Liquid Shop.
    LiquidShop = "LiquidShop"
    #: Given by an Alchemy bubble: the Level Up Gift's drops.
    Bubble = "Bubble"
    #: Won by an Arcade ball.
    Arcade = "Arcade"
    #: Given by a tier of the Idle Skilling Crossover.
    Crossover = "Crossover"
    #: Harvested from a Mining node.
    Mining = "Mining"
    #: Harvested from a Choppin tree.
    Choppin = "Choppin"
    #: Harvested from a Catching node.
    Catching = "Catching"
    #: Caught in a trap: a critter, or its shiny.
    Trapping = "Trapping"
    #: Smelted at the forge from its ore.
    Forge = "Forge"
    #: Made by combining obols of the tier below.
    ObolCombining = "ObolCombining"
    #: Handed over in a dungeon: a run's rewards and what its monsters drop.
    Dungeon = "Dungeon"
    #: The Souls a Worship totem battle rewards.
    Worship = "Worship"
    #: Dropped by casting a talent, or by a talent's own roll.
    Talent = "Talent"
    #: Dropped by a star sign's roll.
    StarSign = "StarSign"
    #: Traded for on one of World 2's islands.
    IslandExpedition = "IslandExpedition"
    #: Dropped by any monster while an event runs: the event's box, and its tokens.
    EventDrop = "EventDrop"
    #: Written down by hand, because nothing in the game says.
    Custom = "Custom"
