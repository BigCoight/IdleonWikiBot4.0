"""The rocks each spelunking tunnel turns up."""

from __future__ import annotations

from idleonwikibot.models.world_7.spelunking.discovery import SpelunkingDiscovery
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place


class SpelunkingDiscoveryRepo(Repository[SpelunkingDiscovery]):
    """`SpelunkRocks`, keyed by the rock's name.

    Ten groups, one per tunnel, and the group's position is the only thing that
    says which tunnel a rock belongs to -- so the tunnel is carried on the row
    rather than being left implicit in the export's ordering.
    """

    tunnels = GroupedSection(SpelunkingDiscovery, "SpelunkRocks", group="tunnel")
    place = Place("Spelunking")

    def build(self) -> None:
        for tunnel in self.tunnels:
            for rock in tunnel.rows.values():
                self.add(str(rock.name), rock)

