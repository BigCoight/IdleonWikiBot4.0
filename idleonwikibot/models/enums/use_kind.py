"""What kind of thing asks for an item."""

from __future__ import annotations

from enum import StrEnum


class UseKind(StrEnum):
    """The ways an item is spent.

    Deliberately its own vocabulary rather than `SourceKind` read backwards. The
    two are not mirrors of each other: `Recipe` as a source means the item is
    what the anvil makes and as a use means it is what the anvil eats, and a
    single enum shared between them would make those two the same word for two
    opposite claims. Several members have no counterpart in either direction --
    nothing is *sourced* from a salt lick and nothing is *spent* on a drop.
    """

    #: An ingredient of an anvil recipe.
    Recipe = "Recipe"
    #: Brewed into a bubble.
    Bubble = "Bubble"
    #: Brewed into a vial.
    Vial = "Vial"
    #: Set into a jewel.
    Jewel = "Jewel"
    #: Built into a lab chip.
    Chip = "Chip"
    #: Handed in for a post office order.
    PostOffice = "PostOffice"
    #: Handed in for a quest.
    Quest = "Quest"
    #: Refined into salts.
    Refinery = "Refinery"
    #: Fed to the salt lick.
    SaltLick = "SaltLick"
    #: Traded to Glimbo at Minehead.
    Glimbo = "Glimbo"
    #: Spent levelling a town building.
    Building = "Building"
    #: The soul a prayer is bought with.
    Prayer = "Prayer"
    #: The monster drop a character's Anvil points are bought with.
    AnvilPoint = "AnvilPoint"
