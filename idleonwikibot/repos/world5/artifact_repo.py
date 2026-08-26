"""Artifact."""

from __future__ import annotations

from idleonwikibot.models.world5.artifact import Artifact
from idleonwikibot.repos.base import Repository


class ArtifactRepo(Repository[Artifact]):
    sections = ("ArtifactInfo",)
    category = "Worlds/5"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Artifact.from_row(raw)
            except ValueError as error:
                self.version.problem(f"ArtifactInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
