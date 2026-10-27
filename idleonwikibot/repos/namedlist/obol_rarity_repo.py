"""Obol rarities."""

from __future__ import annotations

from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.namedlist.base import NamedListRepo


class ObolRarityRepo(NamedListRepo):
    sections = ("ObolRarities",)
    place = Place("Obols")
