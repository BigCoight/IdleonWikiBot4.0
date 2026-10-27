"""One of the Crop Scientist's bonuses."""

from __future__ import annotations

from idleonwikibot.models.world_6.farming.crop_scientist.farming_crop_scientist import (
    FarmingCropScientist,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entries of `NinjaInfo` read in step.
DESCRIPTION = section_index("NinjaInfo", "FarmingCropScientistDescription")


class FarmingCropScientistRepo(Repository[FarmingCropScientist]):
    """`NinjaInfo[31]`, keyed by the bonus's number.

    The screen fills the `{` of entry `s` with `FarmingStuffs("CropSCbonus", s)`.
    The amount is computed from the crops found, so only the text is data.
    """

    sections = ("NinjaInfo",)
    place = Place("Farming", "Crop Scientist")

    def build(self) -> None:
        found = in_step(self, "NinjaInfo", DESCRIPTION)
        if found is None:
            return
        for index, (description,) in enumerate(zip(*found, strict=True)):
            try:
                row = FarmingCropScientist(
                    index=index,
                    description=description,
                )
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{DESCRIPTION}][{index}]: {error}")
                continue
            self.add(str(index), row)
