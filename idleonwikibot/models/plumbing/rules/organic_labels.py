"""What an Organic Label does: see ``facts/plumbing/rules/organic_labels.py``."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class OrganicLabels(Model):
    """The ``organic_labels`` record."""

    #: The index of ``Spelunk`` listing the labelled Exotic Market upgrades.
    list: int
    #: What a labelled upgrade's bonus is multiplied by.
    bonus: float
    #: What the levels a purchase gives a labelled upgrade are multiplied by, before rounding up.
    levels: float
