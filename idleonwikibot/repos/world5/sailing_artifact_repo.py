"""Artifact."""

from __future__ import annotations

from idleonwikibot.models.world5.sailing_artifact import SailingArtifact
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.places import Place


class SailingArtifactRepo(Repository[SailingArtifact]):
    sections = ("ArtifactInfo",)
    place = Place("Sailing", "Artifacts")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = SailingArtifact.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ArtifactInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
