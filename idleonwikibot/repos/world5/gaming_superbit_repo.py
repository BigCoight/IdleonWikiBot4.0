"""GamingSuperbits."""

from __future__ import annotations

from idleonwikibot.models.world5.gaming_superbits import GamingSuperbit
from idleonwikibot.repos.base import Repository


class GamingSuperbitRepo(Repository[GamingSuperbit]):
    sections = ("GamingUpg",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = GamingSuperbit.from_row(raw)
            except ValueError as error:
                self.version.problem(f"GamingUpg row {index}: {error}")
                continue
            # Keyed by its description, and a description a bit before it holds by
            # the bit's name as well: Snail Genesis and Snail Zenith share one, and a
            # bit the keyed view drops is one no bonus can reach.
            key = str(row.description)
            if self.get(key) is not None:
                key = f"{key} ({row.name})"
            self.add(key, row)
