"""Monsters."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class Monster(Model):
    """One monster, as the game registers it.

    Registered by ``addNewMonster`` rather than laid out as a row, so the fields
    arrive already named and are kept under those names. ``internal_name`` is the
    registration key -- ``ForgeA`` -- and is what the rest of the data refers to
    a monster by; ``name`` is what a player sees.

    ``name`` is display text, **not title text**. Title-casing damages 34 of
    the 398 names: ``TV`` becomes ``Tv``, ``IdleOn 4th Anniversary`` becomes
    ``Idleon``, ``RIP Tide`` becomes ``Rip Tide``, and every chest's
    ``Chest(W1)`` becomes ``Chest(w1)``. Title-casing is for short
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
    #: Whether the game draws a boss health bar over it (`RANDOlist[65]`).
    #: `None` on a build that has no such list.
    boss_hp_bar: bool | None = None

    class Meta:
        match_on = "internal_name"
        #: The monster's attack, written as a list of two. Every one of the 409
        #: has exactly two and the second is ``1`` on 398 of them; the wiki's
        #: own enemy infobox has always read the first as the attack and
        #: ignored the rest.
        first_only = ("damages",)
        #: How the sprite is drawn, and nothing a player can act on: which face
        #: the sheet uses, how far it is nudged, how tall it is, which frame it
        #: walks and dies on. A patch note saying a rat's death frame moved from
        #: 21 to 22 is this project reading an animation table out loud.
        hide = (
            "monster_face",
            "monster_offset_x",
            "monster_offset_y",
            "height_of_monster",
            "monster_moving",
            "moving_frame",
            "death_frame",
            "internal_name",
        )

    def render(self) -> str:
        return self.name
