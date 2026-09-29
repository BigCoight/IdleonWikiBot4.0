"""DreamChallenge."""

from __future__ import annotations

from idleonwikibot.models.equinox.equinox_challenge import EquinoxChallenge
from idleonwikibot.repos.base import Repository


class EquinoxChallengeRepo(Repository[EquinoxChallenge]):
    sections = ("DreamChallenge",)
    category = "Misc/Equinox"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = EquinoxChallenge.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DreamChallenge row {index}: {error}")
                continue
            self.add(f"{index}", row)
