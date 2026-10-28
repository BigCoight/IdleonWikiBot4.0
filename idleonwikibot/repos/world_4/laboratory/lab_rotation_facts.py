"""The ``lab_rotation`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_4.laboratory.lab_rotation import LAB_ROTATION
from idleonwikibot.models.world_4.laboratory.lab_rotation import LabRotation
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class LabRotationFacts(OneRowFacts[LabRotation]):
    """``lab_rotation``, published as one row, ``lab_rotation``: which chips and jewel the Chip
    Repository sells each week.
    """

    source_fact = LAB_ROTATION
    key = "lab_rotation"
    place = Place("Laboratory")
