"""Monsters."""

from __future__ import annotations

from models.base import Model
from models.types import Count, TitleText


class Monster(Model):
    """One monster, as the game registers it.

    Registered by ``addNewMonster`` rather than laid out as a row, so the fields
    arrive already named and are kept under those names. ``internal_name`` is the
    registration key -- ``ForgeA`` -- and is what the rest of the data refers to
    a monster by; ``name`` is what a player sees.
    """

    internal_name: str
    name: TitleText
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
