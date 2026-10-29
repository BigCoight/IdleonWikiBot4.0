"""Monsters."""

from __future__ import annotations

from pydantic import AliasChoices, Field
from pydantic.alias_generators import to_camel

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


def _game(name: str, field: str) -> AliasChoices:
    """The game's spelling of a field, then the export's and the field's own (a row read back from an export)."""
    return AliasChoices(name, to_camel(field), field)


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
    name: DisplayText = Field(validation_alias=_game("Name", "name"))
    afk_type: str = Field(validation_alias=_game("AFKtype", "afk_type"))
    monster_face: Count = Field(validation_alias=_game("MonsterFace", "monster_face"))
    monster_offset_x: int = Field(validation_alias=_game("MonsterOffsetX", "monster_offset_x"))
    monster_offset_y: int = Field(validation_alias=_game("MonsterOffsetY", "monster_offset_y"))
    height_of_monster: int = Field(validation_alias=_game("HeightOfMonster", "height_of_monster"))
    monster_moving: Count = Field(validation_alias=_game("MonsterMoving", "monster_moving"))
    moving_frame: Count = Field(validation_alias=_game("MovingFrame", "moving_frame"))
    death_frame: Count = Field(validation_alias=_game("DeathFrame", "death_frame"))
    respawn_time: Count = Field(validation_alias=_game("RespawnTime", "respawn_time"))
    monster_hp_total: Count = Field(validation_alias=_game("MonsterHPTotal", "monster_hp_total"))
    type: str = Field(validation_alias=_game("Type", "type"))
    special_type: str = Field(validation_alias=_game("SpecialType", "special_type"))
    exp_given: Count = Field(validation_alias=_game("ExpGiven", "exp_given"))
    exp_type: Count = Field(validation_alias=_game("ExpType", "exp_type"))
    defence: Count = Field(validation_alias=_game("Defence", "defence"))
    move_speed: Count = Field(validation_alias=_game("MoveSPEED", "move_speed"))
    damages: list[int] = Field([], validation_alias=_game("Damages", "damages"))
    #: Whether the game draws a boss health bar over it (`RANDOlist[65]`).
    #: `None` on a build that has no such list.
    boss_hp_bar: bool | None = None
    #: The registration's own record of how the shims added it; read so a definition validates whole, never exported.
    registered_by: str | None = Field(None, validation_alias="registeredBy", exclude=True)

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
