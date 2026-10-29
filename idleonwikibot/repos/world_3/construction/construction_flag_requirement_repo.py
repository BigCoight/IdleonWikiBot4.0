"""The Construction board's flag requirements."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Figures
from idleonwikibot.models.world_3.construction.construction_flag_requirement import (
    ConstructionFlagRequirement,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Value
from idleonwikibot.repos._core.places import Place


class ConstructionFlagRequirementRepo(Repository[ConstructionFlagRequirement]):
    """`FlagReqs`, keyed by board slot.

    One flat list of 96 numbers, one per slot of the board. The displayed
    requirement is 25 times the stored one; see the model.
    """

    requirements = Value(Figures, "FlagReqs")
    place = Place("Construction")

    def build(self) -> None:
        for slot, value in enumerate(self.requirements.values):
            try:
                entry = ConstructionFlagRequirement.model_validate({"slot": slot, "requirement": value})
            except ValueError as error:
                self.version.problem(f"FlagReqs[{slot}]: {error}")
                continue
            self.add(str(slot), entry)
