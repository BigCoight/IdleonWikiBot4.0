"""Artifact."""

from __future__ import annotations

from idleonwikibot.facts.world_5.sailing.artifacts.sailing_artifact_caps import (
    SAILING_ARTIFACT_CAPS,
)
from idleonwikibot.models.world_5.sailing.artifacts.sailing_artifact import (
    SailingArtifact,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class SailingArtifactRepo(Repository[SailingArtifact]):
    """`ArtifactInfo`, keyed by the artifact's name, with the cap a rule reads its main bonus under."""

    rows = Section(SailingArtifact, "ArtifactInfo")
    place = Place("Sailing", "Artifacts")

    def build(self) -> None:
        caps = self.fact(SAILING_ARTIFACT_CAPS)
        for index, row in self.rows.items():
            if caps is not None:
                row.main_cap = caps.caps.get(str(index))
            self.add(str(row.name), row)
