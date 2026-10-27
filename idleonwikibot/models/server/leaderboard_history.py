"""LeaderboardHistory."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class LeaderboardHistory(Model):
    """One place in the top three of one board on one recorded day.

    A board is one tournament division (``T0``..) or raid tier (``R0``..), by the
    index the client reads its document under. **Only the last line recorded for
    a day exists**, which is the final standing when a run landed after the
    board finished; a board nobody read has no rows.
    """

    #: ``T0``, ``R2``: the kind's letter and the division or tier index.
    board: str
    #: ``tournament`` or ``raid``.
    kind: str
    #: The division or tier index in the client's document name.
    index: Count
    #: The tournament day or the raid day the run read beside the board.
    day: Count
    #: 1 for first place.
    place: Count
    #: The player's public display name.
    name: str
    #: Tournament points, or for a raid the pets that survived.
    score: float
    #: A raid's Pet Power, which breaks a tie on ``score``. None for a tournament.
    pet_power: float | None = None
    #: The pets as the server lists them, one token each, in the server's order.
    pets: list[str] = []
    #: When the board was read, UTC.
    taken: str

    class Meta:
        hide = ("index",)
