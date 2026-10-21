"""Obol shapes."""

from __future__ import annotations

from idleonwikibot.repos.namedlist.base import NamedListRepo
from idleonwikibot.repos.places import Place


class ObolShapeRepo(NamedListRepo):
    sections = ("ObolShapes",)
    place = Place("Obols")
