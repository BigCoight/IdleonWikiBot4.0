"""One outcome of opening an event box."""

from __future__ import annotations

from idleonwikibot.models.misc.roll_outcome import RollOutcome


class EventBoxOutcome(RollOutcome):
    """One thing an event box can hand out when opened.

    ``box`` is the box's item id; ``trigger`` and ``opens_with`` are the code
    that opens it (``this._TRIGGERtext`` and the open function), which is how a
    box and its contents are tied together -- a new edition of a box rewrites
    that branch in place, so a build holds one edition.
    """

    box: str
    trigger: str
    opens_with: str
