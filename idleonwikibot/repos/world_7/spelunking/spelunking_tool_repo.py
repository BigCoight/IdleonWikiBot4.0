"""Spelunking's tools."""

from __future__ import annotations

from idleonwikibot.models.world_7.spelunking.spelunking_tool import SpelunkingTool
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` read at the selected tool.
NAME, REACH, STRENGTH, STAMINA = section_indexes(
    "Spelunky",
    "SpelunkingToolName",
    "SpelunkingToolReach",
    "SpelunkingToolStrength",
    "SpelunkingToolStamina",
)


class SpelunkingToolRepo(Repository[SpelunkingTool]):
    """`Spelunky[10..13]`, keyed by the tool's position.

    The cave reads all four at the selected tool (`GenINFO[92]`): the distance
    within which a swing hits, `Spelunky[10]`; the number the swing carries,
    `[11]`; the stamina it costs, `[12]`; and the name the toolkit draws,
    `[13]`.
    """

    sections = ("Spelunky",)
    place = Place("Spelunking")

    def build(self) -> None:
        found = in_step(self, "Spelunky", NAME, REACH, STRENGTH, STAMINA)
        if found is None:
            return
        for index, (name, reach, strength, stamina) in enumerate(
            zip(*found, strict=True)
        ):
            try:
                row = SpelunkingTool(
                    index=index,
                    name=name,
                    reach=reach,
                    strength=strength,
                    stamina_cost=stamina,
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{NAME}][{index}]: {error}")
                continue
            self.add(str(index), row)
