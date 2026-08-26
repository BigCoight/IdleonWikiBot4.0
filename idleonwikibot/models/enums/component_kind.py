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
    Crop = "Crop"
    Jade = "Jade"
    Summon = "Summon"
    Liquid = "Liquid"
    Spice = "Spice"
    Meal = "Meal"
    SailTreasure = "SailTreasure"
