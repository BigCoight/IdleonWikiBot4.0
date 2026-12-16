"""The Dawg Den's amplifiers."""

from __future__ import annotations

from idleonwikibot.models.world_5.the_caverns.the_den.den_amplifier import DenAmplifier
from idleonwikibot.repos._core.across import Chunks
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class DenAmplifierRepo(Repository[DenAmplifier]):
    """``HolesInfo``'s ``DenAmplifiers``, a name then its description, keyed by the amplifier's position."""

    amplifiers = Chunks(DenAmplifier, "HolesInfo", "DenAmplifiers", position="index")
    place = Place("The Caverns", "The Den")
