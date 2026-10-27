"""Obol shapes."""

from __future__ import annotations

from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.obols.base import NamedListRepo


class ObolShapeRepo(NamedListRepo):
    sections = ("ObolShapes",)
    place = Place("Obols")
