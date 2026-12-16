"""The plots of Jelly Operation slots the player may buy."""

from __future__ import annotations

from idleonwikibot.facts.world_7.jelly_operation.jelly_slots import JELLY_SLOTS
from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.jelly_operation.jelly_plot import JellyPlot
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The entry of `Research` holding the plots, one comma-joined row each.
PLOTS = section_index("Research", "SlotUnlocked")


class JellyPlotRepo(Repository[JellyPlot]):
    """`Research[50]`, keyed by the plot's number from 1.

    Which value of a row is the first slot, the width and the height is read
    from the code (``jelly_slots``).
    """

    sections = ("Research",)
    research_lists = Section(Texts, "Research")
    place = Place("Jelly Operation", plumbing=True)

    def build(self) -> None:
        record = self.fact(JELLY_SLOTS)
        if record is None:
            return
        section = values_by_position(self.research_lists)
        if len(section) <= PLOTS:
            self.version.problem(
                f"Research has {len(section)} entries; the Jelly plots are at {PLOTS}"
            )
            return
        for place, row in enumerate(section[PLOTS]):
            try:
                values = [int(float(one)) for one in str(row).split(",")]
                plot = JellyPlot(
                    number=place + 1,
                    first_slot=values[record.plot_start_field],
                    across=values[record.plot_across_field],
                    down=values[record.plot_down_field],
                    width=record.plot_width,
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Research[{PLOTS}] plot {place + 1}: {error}")
                continue
            self.add(str(place + 1), plot)
