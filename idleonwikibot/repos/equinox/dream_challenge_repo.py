"""DreamChallenge."""

from __future__ import annotations

from idleonwikibot.models.equinox.dream_challenge import DreamChallenge
from idleonwikibot.repos.base import Repository


class DreamChallengeRepo(Repository[DreamChallenge]):
    sections = ("DreamChallenge",)
    category = "Misc/Equinox"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = DreamChallenge.from_row(raw)
            except ValueError as error:
                self.version.problem(f"DreamChallenge row {index}: {error}")
                continue
            self.add(f"{index}", row)
