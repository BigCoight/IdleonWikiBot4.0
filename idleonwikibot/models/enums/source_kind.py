"""What kind of place an item comes from."""

from __future__ import annotations

from enum import StrEnum


class SourceKind(StrEnum):
    """The routes by which an item reaches a player.

    3.0 modelled each as its own `Source` subclass, seven classes differing only
    in the wikitext they rendered. One enum says the same thing and gives the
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
    #: Written down by hand, because nothing in the game says.
    Custom = "Custom"
