"""The ``menagerie_ladles`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_ladles import (
    MENAGERIE_LADLES,
)
from idleonwikibot.models.world_7.luminous_menagerie.menagerie_ladles import (
    MenagerieLadles,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class MenagerieLadlesFacts(OneRowFacts[MenagerieLadles]):
    """``menagerie_ladles``, published as one row, ``menagerie``: the Cooking time each Ladle the Blue
    Jellyfish holds gives every day.
    """

    source_fact = MENAGERIE_LADLES
    key = "menagerie"
    place = Place("Luminous Menagerie")
