"""Feather."""

from __future__ import annotations

from idleonwikibot.models.world_1.orion.orion_feather import OrionFeather
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class OrionFeatherRepo(Repository[OrionFeather]):
    rows = Section(OrionFeather, "Owlz")
    place = Place("Orion")
    row_key = "name"
