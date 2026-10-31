"""Sigil."""

from __future__ import annotations

from idleonwikibot.models.world_2.alchemy.sigils.alchemy_sigil import AlchemySigil
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class AlchemySigilRepo(Repository[AlchemySigil]):
    rows = Section(AlchemySigil, "SigilDesc")
    place = Place("Alchemy", "Sigils")
    row_key = "name"
