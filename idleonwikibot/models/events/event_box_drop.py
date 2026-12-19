"""The event box monsters drop."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class EventBoxLevelStep(Model):
    """One term of the roll's bound: ``times`` more per ``per_levels`` levels."""

    times: Numeric
    per_levels: Numeric


class EventBoxSlotCap(Model):
    """A gate ``below > OptionsListAccount[slot]``: the drop stops at ``below``."""

    slot: Count
    below: Numeric

    class Meta:
        hide = ("slot",)


class EventBoxCapReward(Model):
    """What the drop that brings ``slot`` to ``at`` adds, by account slot."""

    slot: Count
    at: Numeric
    raises: dict[str, Numeric] = {}

    class Meta:
        hide = ("slot",)


class EventToken(Model):
    """An item dropped beside the roll on any kill the gates pass, unless ``unless`` holds, or where
    ``when`` holds."""

    item: str
    #: The test that withholds it, as the code writes it.
    unless: str | None = None
    #: The test it drops on, as the code writes it, where the code tests that rather than withholds.
    when: str | None = None
    #: The account slots its drop sets, by slot.
    sets: dict[str, Numeric] = {}


class EventBoxDrop(Model):
    """The event box monsters drop, as one build's kill handler rolls it.

    Read off the code (``facts.events.event_box_drop``). One row per build,
    keyed ``drop``. The box is :attr:`item`: a literal up to 1.09, and from
    1.09a the build's ``Event_BoxDrop`` name, which :attr:`item_from` records.
    The chance per kill is 1 in :attr:`one_in`; where the bound has the shape
    ``max(at_least, base + Σ times·floor(min(level_cap, level)/per_levels))`` its numbers are kept.
    """

    key: str = "drop"
    item: str | None = None
    #: The name the box is read from, where the code names it rather than
    #: writing it.
    item_from: str | None = None
    #: ``<behaviour>.<method>`` holding the drop.
    place: str
    #: Every gate before the roll, as the code writes it.
    gates: list[str] = []
    one_in: str
    one_in_at_least: Numeric | None = None
    one_in_base: Numeric | None = None
    one_in_steps: list[EventBoxLevelStep] = []
    #: The level the bound stops rising at, where the code holds the level under one.
    one_in_level_cap: Numeric | None = None
    #: The character level the drop needs to be above, where a gate says so.
    level_above: Numeric | None = None
    caps: list[EventBoxSlotCap] = []
    #: The account slots each drop raises, by slot.
    on_drop: dict[str, Numeric] = {}
    at_cap: EventBoxCapReward | None = None
    tokens: list[EventToken] = []
    #: The character level the tokens drop from; None where they drop at any level the gates pass.
    tokens_from_level: Numeric | None = None

    class Meta:
        match_on = "key"
        hide = ("key",)

    def render(self) -> str:
        return f"{self.item or self.item_from}: 1 in {self.one_in}"
