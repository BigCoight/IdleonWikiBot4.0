"""The Construction board's flag requirements."""

from __future__ import annotations

from idleonwikibot.models.world3.flag_requirement import FlagRequirement
from idleonwikibot.repos.base import Repository


class FlagRequirementRepo(Repository[FlagRequirement]):
    """`FlagReqs`, keyed by board slot.

    One flat list of 96 numbers, one per slot of the board. The displayed
    requirement is 25 times the stored one; see the model.
    """

    sections = ("FlagReqs",)
    category = "Worlds/3"

    def build(self) -> None:
        for slot, value in enumerate(self.section()):
            try:
                entry = FlagRequirement(slot=slot, requirement=value)
            except ValueError as error:
                self.version.problem(f"FlagReqs[{slot}]: {error}")
                continue
            self.add(str(slot), entry)
