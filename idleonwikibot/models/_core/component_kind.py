"""What kind of thing a crafting component refers to."""

from __future__ import annotations

from enum import StrEnum


class ComponentKind(StrEnum):
    """The game names most components by item, but some by index into a table.

    ``Liquid3`` is the third alchemy liquid, ``Meal0`` the first meal, ``W6item1``
    a quantity of crop 4. Recording which kind it is keeps the reference
    meaningful instead of leaving a bare number in an item field.
    """

    Item = "Item"
    #: A quest reward, not a crafting ingredient. `Experience0` is class
    #: experience, `COIN` is coins, `SmithingRecipes1` unlocks a recipe and
    #: `TalentBook1` grants levels of a special talent -- the last two carry the
    #: thing they point at rather than the code the game writes.
    Experience = "Experience"
    Coin = "Coin"
    Recipe = "Recipe"
    Talent = "Talent"
    Crop = "Crop"
    Jade = "Jade"
    Summon = "Summon"
    Liquid = "Liquid"
    Spice = "Spice"
    Meal = "Meal"
    SailTreasure = "SailTreasure"
