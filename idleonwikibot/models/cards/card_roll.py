"""One roll the game's code makes for a card that a Worship trial or a trap gives."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class CardRoll(Model):
    """One card roll and the place (``<behaviour>.<method>``) that makes it.

    A Worship trial's soul card is ``chance`` times the card drop multiplier. A trap's critter card is
    ``pow(seconds / per_hour * times, power)`` times the multiplier over ``percent``, ``seconds`` the time the
    trap was set.
    """

    #: The kind of source (`SourceKind`) whose cards the roll gives.
    kind: str
    #: The place that makes the roll, ``<behaviour>.<method>``.
    group: str
    chance: float | None = None
    per_hour: float | None = None
    times: float | None = None
    power: float | None = None
    percent: float | None = None

    def render(self) -> str:
        if self.chance is not None:
            return f"{self.kind} {self.group}: {self.chance:g}"
        return f"{self.kind} {self.group}: pow(seconds / {self.per_hour:g} * {self.times:g}, {self.power:g}) / {self.percent:g}"
