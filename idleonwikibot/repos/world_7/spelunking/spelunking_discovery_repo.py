"""The rocks each spelunking tunnel turns up."""

from __future__ import annotations

from idleonwikibot.models.world_7.spelunking.discovery import SpelunkingDiscovery
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class SpelunkingDiscoveryRepo(Repository[SpelunkingDiscovery]):
    """`SpelunkRocks`, keyed by the rock's name.

    Ten groups, one per tunnel, and the group's position is the only thing that
    says which tunnel a rock belongs to -- so the tunnel is carried on the row
    rather than being left implicit in the export's ordering.
    """

    sections = ("SpelunkRocks",)
    place = Place("Spelunking")

    def build(self) -> None:
        for tunnel, rows in enumerate(self.section()):
            for position, row in enumerate(rows):
                try:
                    rock = SpelunkingDiscovery.from_row(row, tunnel=tunnel)
                except ValueError as error:
                    self.version.problem(
                        f"SpelunkRocks[{tunnel}] row {position}: {error}"
                    )
                    continue
                self.add(str(rock.name), rock)
