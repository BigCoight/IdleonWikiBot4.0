"""A row from before a model's later columns still reads."""

from __future__ import annotations

from idleonwikibot.models.world_5.sailing.artifacts.sailing_artifact import (
    SailingArtifact,
)

FIRST_FORM = ["Moai_Head", "10", "5", "1", "Shrines_from_any_map!", "Shrines_+100%_faster!", "100"]


def test_an_artifact_row_without_the_later_forms_reads() -> None:
    artifact = SailingArtifact.from_row(FIRST_FORM)

    assert artifact.ancient_bonus_qty == 100
    assert artifact.eldritch_bonus is None
    assert artifact.verisimilitude_bonus is None
