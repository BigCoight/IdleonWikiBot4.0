"""The ``class_drops`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.talents.classes.class_drops import CLASS_DROPS
from idleonwikibot.models.talents.classes.class_drops import ClassDrops
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class ClassDropsFacts(OneRowFacts[ClassDrops]):
    """``class_drops``, published as one row, ``classes``: the Death Bringer, Wind Walker and Arcane
    Cultist kill drops: who gives them, which, and how many.
    """

    source_fact = CLASS_DROPS
    key = "classes"
    place = Place("Classes")
