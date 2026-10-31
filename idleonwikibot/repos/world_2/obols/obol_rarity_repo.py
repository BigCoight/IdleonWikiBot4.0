"""Obol rarities."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.world_2.obols.base import NamedListRepo


class ObolRarityRepo(NamedListRepo):
    names = Section(Texts, "ObolRarities", one=True)
    place = Place("Obols")
