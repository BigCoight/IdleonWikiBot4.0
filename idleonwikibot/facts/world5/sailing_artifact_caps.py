"""The artifacts whose main bonus the game reads only up to a cap.

A rule that reads an artifact's main bonus through ``min`` adds no more than
the cap, however high the artifact's form raises the bonus. The loot pile's
size reads the Dreamcatcher's so::

    MaxChests: min(34, round(5 + ... + min(4, Sailing("ArtifactBonus", 19, 0)) + ...))
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.values import number, rows, table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


def _caps(groups: Json) -> Record:
    """Each capped artifact's index, with the least cap any rule reads it under."""
    return {"caps": {
        artifact: min(number(one, "cap") for one in rows(found))
        for artifact, found in sorted(table(groups).items(), key=lambda one: int(one[0]))
    }}


class SailingArtifactCaps(Model):
    """The ``sailing_artifact_caps`` record: an artifact's index to the most its main bonus adds."""

    caps: dict[str, float]


SAILING_ARTIFACT_CAPS = Fact(
    name="sailing_artifact_caps",
    at=WHOLE_FILE,
    about="the artifacts whose main bonus a rule reads only up to a cap",
    read=Collect(
        'min($cap, Sailing("ArtifactBonus", $artifact, 0))',
        holes={"cap": Number(), "artifact": Int()},
        anchor=Literal("ArtifactBonus"),
        by="artifact",
        record=_caps,
    ),
    gives=SailingArtifactCaps,
    place=Place("Sailing", "Artifacts"),
)
