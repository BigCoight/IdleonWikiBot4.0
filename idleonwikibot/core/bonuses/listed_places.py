"""A place a stat's formula names (`places.Place`), as the stat index lists it."""

from __future__ import annotations

from idleonwikibot.core.bonuses.places import Place
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusPlace


def listed_place(place: Place, name: str, replaces: bool, fixed: float | None, includes: list[str]) -> StatBonusPlace:
    """``place`` as its stat lists it, with the game's ``name`` for it and what the formula does there."""
    return StatBonusPlace(id=str(place), kind=place.kind, start=place.start, end=place.end, name=name,
                          replaces=replaces, fixed=fixed, includes=includes)


def place_order(place: Place) -> tuple[str, int, int]:
    """The order a stat lists its places in: by kind, then range, an open end first."""
    return (place.kind, place.start or 0, place.end or 0)
