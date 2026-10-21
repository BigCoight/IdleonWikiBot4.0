"""Obol rarities."""

from __future__ import annotations

from idleonwikibot.repos.namedlist.base import NamedListRepo
from idleonwikibot.repos.places import Place


class ObolRarityRepo(NamedListRepo):
    sections = ("ObolRarities",)
    place = Place("Obols")
