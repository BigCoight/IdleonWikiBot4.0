"""Which frame of the player's gear sheets shows which item, as the actors' code picks it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class ToolFrames(Model):
    """Player animations whose weapon sheet holds one block of ``size`` frames per tool."""

    #: The player animations sharing this block size.
    animations: list[str] = []
    #: Frames per tool: the tool's block starts at ``ID * size``.
    size: int = 0

    class Meta:
        match_on = "animations"


class GearFrames(Model):
    """How the weapon, helmet, cape and shirt actors choose a frame from an item's ``ID``.

    Each gear actor follows the player and reads the equipped item's ``ID``:

    - **weapon**: on an attack animation, block ``ID`` of the player's frame count
      (``ID - shift_less`` where the animation starts ``shift_lead`` and is not
      ``shift_whole``); on a ``typed`` animation, the one frame ``ID`` plus the
      weapon type's offset (``NumberOfWeaponsMAP``); on a skilling animation, block
      ``ID * size`` of the tool in ``EquipmentOrder[tool_row][animation - tool_first]``;
    - **helmet**: frame ``ID + helmet_shift`` of the item in the first filled of ``helmet_slots``;
    - **cape** and **shirt**: the animation named by the item's ``ID``; a shirt's
      frames are every player animation's, each starting at its ``shirt_offsets`` entry.
    """

    #: Weapon ``Type`` as the game spells it -> the player's attack animation.
    attacks: dict[str, str] = {}
    #: The attack animation of any other weapon type.
    attack_otherwise: str = ""
    #: The ``EquipmentOrder[0]`` slot the weapon is read from.
    weapon_slot: int = 0
    shift_lead: str = ""
    shift_whole: str = ""
    shift_less: int = 0
    #: Player animations whose weapon frame is ``ID`` plus the type's offset.
    typed: list[str] = []
    tools: list[ToolFrames] = []
    tool_row: int = 0
    tool_first: int = 0
    #: ``EquipmentOrder[0]`` slots the helmet sheet is read for, first first.
    helmet_slots: list[int] = []
    helmet_shift: int = 0
    cape_slot: int = 0
    shirt_slot: int = 0
    #: Player animation -> the shirt frame its first frame is drawn on.
    shirt_offsets: dict[str, int] = {}

    class Meta:
        match_on = "weapon_slot"

    def shifted(self, animation: str) -> bool:
        """Whether the weapon block on ``animation`` is ``ID - shift_less``."""
        return animation.startswith(self.shift_lead) and animation != self.shift_whole

    def tool_of(self, animation: str) -> tuple[int, int] | None:
        """The ``EquipmentOrder[tool_row]`` slot of the tool ``animation`` draws, and its block size."""
        for one in self.tools:
            if animation in one.animations and animation.isdigit():
                return int(animation) - self.tool_first, one.size
        return None

    def render(self) -> str:
        return (f"{len(self.attacks) + 1} attack animations, {len(self.typed)} typed, "
                f"{sum(len(one.animations) for one in self.tools)} tool animations, "
                f"{len(self.shirt_offsets)} shirt offsets")
