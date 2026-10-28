"""The ``omega_ball_drop`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.enemies.omega_ball_drop import OMEGA_BALL_DROP
from idleonwikibot.models.world_2.arcade.omega_ball_drop import OmegaBallDrop
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class OmegaBallDropFacts(OneRowFacts[OmegaBallDrop]):
    """``omega_ball_drop``, published as one row, ``omega_ball_drop``: when a kill drops an Omega
    Arcade Ball: the unlock it needs and the count the chance falls with.
    """

    source_fact = OMEGA_BALL_DROP
    key = "omega_ball_drop"
    place = Place("Arcade")
