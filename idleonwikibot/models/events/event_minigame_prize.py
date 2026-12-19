"""One prize tier of an event minigame."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class EventMinigamePrizeItem(Model):
    """An item a prize tier hands over, and how many."""

    item: str
    quantity: Numeric


class EventMinigamePrizeGift(Model):
    """A Daily Gifts box a prize tier hands over, as the Daily Gifts calendar types it."""

    skill_type: Count
    box_type: Count


class EventMinigamePrize(Model):
    """What one tier of an event minigame pays, and how likely the screen says it is.

    Read off the event screen's code (``facts.events.event_minigames``). The
    build holds one prize chain per minigame, the last edition that used it;
    :attr:`live` marks the chain of the minigame the screen offers now
    (``_GenINFO[213]``), and only its tiers carry the odds the screen shows.

    :attr:`account_slots` is what the tier adds to ``OptionsListAccount``, by
    slot: 310 is the Event Points the shop spends; what 324 holds is asked of the
    developer.
    """

    index: Count
    #: The minigame, as the screen's selector numbers it, or `None` where the
    #: code does not tie the chain to one.
    minigame: Count | None
    live: bool
    #: Where the chain is: the screen's method, and the trigger letter that runs
    #: it, if one does.
    method: str
    trigger: str | None
    #: The tier's place in its chain, from 0, best first.
    tier: Count
    #: The tier's test, as the code writes it; `None` on the last tier.
    test: str | None
    #: The row of the prize card the tier highlights, where it names one.
    row: Count | None
    account_slots: dict[str, Numeric] = {}
    items: list[EventMinigamePrizeItem] = []
    #: Cooking ribbons given, by ribbon number.
    ribbons: list[Count] = []
    #: Daily Gifts boxes given, one entry a box.
    gifts: list[EventMinigamePrizeGift] = []
    #: Payouts whose amount the code computes, as the code writes them.
    computed: list[str] = []
    #: The odds the screen shows for this tier, as it writes them, and as a
    #: fraction; `None` off the live chain.
    chance_shown: str | None = None
    chance: Numeric | None = None

    class Meta:
        match_on = "index"
        hide = ("index", "row")

    def render(self) -> str:
        return f"{self.method} tier {self.tier}"
