"""What a kill gives a Master Class, monster by monster, and each class roll's drops by world."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import (
    Count,
    DisplayText,
    ItemId,
    Numeric,
    TitleText,
)


class ClassDrop(Model):
    """One item a kill of ``monster`` gives a class, by the game's rules, before the player's own bonuses.

    ``roll`` names the `ClassDrops` roll whose class gets it (``bones``, ``dust``, ``tachyons``: the Wind
    Walker's dust, bow, ring, medallion and Novadust are all ``dust``'s class's), or the Parchment monster's
    drop: ``parchment`` for the class its rule names (``killer_class``, the game's class name), ``others`` for
    every other class. ``quantity`` is left out where the rule gives none; ``most`` is one kill's most.
    """

    monster: str = Field(exclude=True)
    roll: str = Field(exclude=True)
    killer_class: TitleText | None = Field(default=None, exclude=True)
    item: str
    chance: Numeric
    quantity: Numeric | None = None
    most: Count = 1

    class Meta:
        match_on = "item"


class RolledItem(Model):
    """A roll's item: its id, and its name as the page writes it (`ItemId`)."""

    id: str
    name: ItemId

    class Meta:
        show = ("id",)


class RolledMonster(Model):
    """A fighting monster a class roll names its item for by the monster's coins: its map (None on none), HP,
    coins, the item and its base quantity."""

    id: str
    name: DisplayText
    area: DisplayText | None
    hp: Count
    coins: Numeric
    item: RolledItem
    quantity: Numeric | None

    class Meta:
        match_on = "id"
        show = ("id",)


class RolledWorld(Model):
    """A world's monsters for one roll, in the game's order."""

    world: str
    monsters: list[RolledMonster]


class ClassRollDrops(Model):
    """One class roll that names its item by the monster's coins (``bones``, ``tachyons``): its chance per kill,
    one kill's most, and each fighting monster's drop for it, by world; a monster on no map is ``unplaced``."""

    roll: str = Field(exclude=True)
    chance: Numeric
    most: Count
    worlds: list[RolledWorld]
    unplaced: list[RolledMonster]

    class Meta:
        match_on = "roll"
