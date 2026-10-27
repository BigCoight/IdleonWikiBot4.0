"""The wind Throwy Darts can roll once a game has so many scoring hits."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class DartsWind(Model):
    """The wind the game can roll once a game has this many scoring hits.

    The wind is re-rolled after every :attr:`every`-th scoring hit; a wind that
    is blowing calms instead unless a draw under :attr:`new_wind_chance` comes
    up, and a calm always gives way to a new wind. The speeds are whole miles
    per hour as the game shows them; the direction is the code's angle in
    degrees, measured with the board straight ahead at 0 (and 360) and
    downward positive.
    """

    hits: Count
    every: Count
    new_wind_chance: Numeric
    speed_low: Count
    speed_high: Count
    direction_low: Numeric
    direction_high: Numeric

    class Meta:
        match_on = "hits"

    def render(self) -> str:
        return f"{self.hits} hits: {self.speed_low}-{self.speed_high} mph"
