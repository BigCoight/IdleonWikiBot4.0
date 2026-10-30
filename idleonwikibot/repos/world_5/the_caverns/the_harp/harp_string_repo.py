"""The harp's strings."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import number_of
from idleonwikibot.models.world_5.the_caverns.the_harp.harp_string import HarpString
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.holes_info import SECTION, entries

#: What a strum does and its level bonus, and the level bonus per level.
TEXTS, PER_LEVEL = section_indexes("HolesInfo", "HarpStringTexts", "HarpStringLVbonus")

#: The game's label between the two texts of a string.
LEVEL_BONUS = "_@_LV_bonus:_"


class HarpStringRepo(Repository[HarpString]):
    """`HolesInfo[45]` and `[47]`, keyed by the string's position.

    A text without the level-bonus label is reported and left out: splitting it
    anywhere else would put part of the strum's effect under the level bonus.
    """

    sections = (SECTION,)
    place = Place("The Caverns", "The Harp")

    def build(self) -> None:
        found = entries(self, TEXTS, PER_LEVEL)
        if found is None:
            return
        texts, per_level = found
        for index, text in enumerate(texts):
            strum, label, bonus = str(text).partition(LEVEL_BONUS)
            if not label:
                self.version.problem(
                    f"HolesInfo[{TEXTS}][{index}] is {text!r}, with no "
                    f"{LEVEL_BONUS!r} between the strum's effect and the level bonus"
                )
                continue
            try:
                string = HarpString(
                    index=index,
                    strum_effect=strum,
                    level_bonus=bonus,
                    level_bonus_per_level=number_of(per_level[index]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"HolesInfo[{TEXTS}][{index}]: {error}")
                continue
            self.add(str(index), string)
