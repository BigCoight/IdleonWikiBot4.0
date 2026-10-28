"""The ``clamworks_class_exp`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.the_clamworks.clamworks_class_exp import (
    CLAMWORKS_CLASS_EXP,
)
from idleonwikibot.models.world_7.the_clamworks.clamworks_class_exp import (
    ClamworksClassExp,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class ClamworksClassExpFacts(OneRowFacts[ClamworksClassExp]):
    """``clamworks_class_exp``, published as one row, ``clamworks``: the class EXP multiplier each
    Clamworks promotion past the eighth adds.
    """

    source_fact = CLAMWORKS_CLASS_EXP
    key = "clamworks"
    place = Place("The Clamworks")
