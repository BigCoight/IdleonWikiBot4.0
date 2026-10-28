"""The ``lab_bubble_levels`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_4.laboratory.lab_bubble_levels import (
    LAB_BUBBLE_LEVELS,
    LabBubbleLevelsRecord,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class LabBubbleLevelsRecordFacts(OneRowFacts[LabBubbleLevelsRecord]):
    """``lab_bubble_levels``, published as one row, ``bubbles``: which bubbles No Bubble Left Behind
    levels each day.
    """

    source_fact = LAB_BUBBLE_LEVELS
    key = "bubbles"
    place = Place("Laboratory")
