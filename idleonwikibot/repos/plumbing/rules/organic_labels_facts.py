"""The ``organic_labels`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.plumbing.rules.organic_labels import ORGANIC_LABELS
from idleonwikibot.models.plumbing.rules.organic_labels import OrganicLabels
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class OrganicLabelsFacts(OneRowFacts[OrganicLabels]):
    """``organic_labels``, published as one row, ``organic_labels``: what an Organic Label does to the
    Exotic Market upgrade it is put on.
    """

    source_fact = ORGANIC_LABELS
    key = "organic_labels"
    place = Place("Rules")
