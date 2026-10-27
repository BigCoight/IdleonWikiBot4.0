"""One outcome of opening an event box."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome


class BoxCounter(Model):
    """The account slot a box raises by one each time one is opened."""

    #: The slot of ``OptionsListAccount``.
    slot: Count
    #: Whether the raise comes before the roll, so a test of the slot in an
    #: outcome's path counts the box being opened.
    before_roll: bool

    class Meta:
        hide = ("slot",)


class BoxRarePrize(Model):
    """A prize that replaces a box's roll, by a chance that moves with the count.

    It can be won on every ``every``-th box opened while fewer than ``below``
    have been, and on 1 in ``one_in`` of the others; then ``hits`` in
    ``max(base - step * boxes opened, floor)`` (a whole number) win it, and
    winning adds ``adds`` to the count.
    """

    item: str
    every: Count
    below: Count
    one_in: Count
    hits: Count
    base: Numeric
    step: Numeric
    floor: Numeric
    adds: Count


class SpawnedStat(Model):
    """``floor(add + mul * level ^ power)``, the level being the character's."""

    add: Numeric
    mul: Numeric
    power: Numeric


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
    #: The box's replacing prize, where its branch has one.
    rare: BoxRarePrize | None = None
    #: The HP and EXP of the monster it spawns, by ``hp`` and ``exp``.
    spawned: dict[str, SpawnedStat] = {}
