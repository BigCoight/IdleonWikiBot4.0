"""The ``lab_board`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_4.laboratory.lab_board import LAB_BOARD
from idleonwikibot.models.world_4.laboratory.lab_board import LabBoard
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class LabBoardFacts(OneRowFacts[LabBoard]):
    """``lab_board``, published as one row, ``board``: the Laboratory mainframe board's connection
    ranges, ring and placements.
    """

    source_fact = LAB_BOARD
    key = "board"
    place = Place("Laboratory")
