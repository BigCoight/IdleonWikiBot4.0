"""One outcome of opening an event box."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.misc.roll_outcome import RollOutcome
from idleonwikibot.models.types import Count


class BoxCounter(Model):
    """The account slot a box raises by one each time one is opened."""

    #: The slot of ``OptionsListAccount``.
    slot: Count
    #: Whether the raise comes before the roll, so a test of the slot in an
    #: outcome's path counts the box being opened.
    before_roll: bool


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
    #: The box's counter; None where its statements raise no single slot by one.
    counter: BoxCounter | None = None
