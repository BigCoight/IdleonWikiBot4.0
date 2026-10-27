"""The family levels that open each character slot."""

from __future__ import annotations

from idleonwikibot.models.account.character_slots.character_slot import CharacterSlot
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The game's "this slot never opens by level". Not a level.
NEVER = pending(99999)


class CharacterSlotRepo(Repository[CharacterSlot]):
    """`NewCharLvReq`, keyed by index.

    Every entry is kept, the sentinel ones included, because the game indexes
    into the list and the gem-shop slots shift where it starts reading.
    """

    sections = ("NewCharLvReq",)
    place = Place("Character Slots")

    def build(self) -> None:
        for index, value in enumerate(self.section()):
            try:
                required = None if int(value) == NEVER else value
                entry = CharacterSlot(index=index, family_level_required=required)
            except (TypeError, ValueError) as error:
                self.version.problem(f"NewCharLvReq[{index}]: {error}")
                continue
            self.add(str(index), entry)
