"""Monsters."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText


class Monster(Model):
    """One monster, as the game registers it.

    Registered by ``addNewMonster`` rather than laid out as a row, so the fields
    arrive already named and are kept under those names. ``internal_name`` is the
    registration key -- ``ForgeA`` -- and is what the rest of the data refers to
    a monster by; ``name`` is what a player sees.

    ``name`` is display text, not title text. It was title-cased until Task 09,
    which damaged 34 of the 398 names: ``TV`` became ``Tv``, ``IdleOn 4th
    Anniversary`` became ``Idleon``, ``RIP Tide`` became ``Rip Tide``, and every
    chest's ``Chest(W1)`` became ``Chest(w1)``. Title-casing is for short
    category labels -- :data:`TitleText` says so itself -- and a monster's name
    is a proper noun the developer has already capitalised.
    """

    internal_name: str
    name: DisplayText
    afk_type: str
    monster_face: Count
    monster_offset_x: int
    monster_offset_y: int
    height_of_monster: int
    monster_moving: Count
    moving_frame: Count
    death_frame: Count
    respawn_time: Count
    monster_hp_total: Count
    type: str
    special_type: str
    exp_given: Count
    exp_type: Count
    defence: Count
    move_speed: Count
    damages: list[int] = []

    class Meta:
        match_on = "internal_name"

    def render(self) -> str:
        return self.name
