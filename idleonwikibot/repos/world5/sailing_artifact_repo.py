"""Artifact."""

from __future__ import annotations

from idleonwikibot.models.world5.sailing_artifact import SailingArtifact
from idleonwikibot.repos.base import Repository


class SailingArtifactRepo(Repository[SailingArtifact]):
    sections = ("ArtifactInfo",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SailingArtifact.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ArtifactInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
