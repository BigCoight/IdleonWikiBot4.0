"""The wind Throwy Darts can roll, by scoring hits, run from its code."""

from __future__ import annotations

from idleonwikibot.core.extract.arithmetic import real, whole
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.account.minigames.darts_rules import DARTS_RULES, Shown, Wind
from idleonwikibot.models.account.minigames.darts_wind import DartsWind
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The scoring hits the rows run at: each change to 60, then wider steps as the wind nears its limit.
HITS_RUN: tuple[int, ...] = bot_parameter((*range(6, 61, 6), 90, 120, 180, 240, 300),
                         why="a bound, step or probe of the bot's own search, not a value of the game")

#: How the wind's roll writes the direction it drew, and the drawing the two
#: components it set.
DIRECTION, WIND_X, WIND_Y = "this._DN", "this._GenINFO[152]", "this._GenINFO[153]"


class DartsWindFacts(Repository[DartsWind]):
    """One row per wind change at each of :data:`HITS_RUN` scoring hits, keyed by the hits; a count the
    wind does not change at is reported.

    The roll's own expressions are run with the hit count bound. **The speed's
    range is the two draws' extremes**: each component is ``30 · factor · f`` at
    the direction's cosine or sine, with ``factor`` drawn for each between the
    draw's bounds, so the length of the wind is ``30 · factor · f`` exactly when
    the two draws agree and lies between those lengths otherwise. The direction
    is ``randomInt(low, high)``, both bounds inclusive.
    """
    place = Place("Minigames")

    def build(self) -> None:
        found = self.fact(DARTS_RULES)
        if found is None:
            return
        wind, shown, hits_term = found.wind, found.shown, str(found.hits)
        every = int(wind.every)
        for hits in HITS_RUN:
            if hits % every:
                self.version.problem(f"DartsWindFacts: the wind does not change at {hits} hits")
                continue
            try:
                low = real(run_rule(str(wind.direction_low), bindings={hits_term: hits}))
                high = real(run_rule(str(wind.direction_high), bindings={hits_term: hits}))
                speeds = [
                    _speed(wind, shown, hits_term, hits, float(low), float(bound))
                    for bound in (wind.factor_low, wind.factor_high)
                ]
                row = DartsWind(
                    hits=hits,
                    every=every,
                    new_wind_chance=wind.new_wind_chance,
                    speed_low=min(speeds),
                    speed_high=max(speeds),
                    direction_low=low,
                    direction_high=high,
                )
            except (RuleRefused, ValueError) as error:
                self.refused(f"{hits} hits", error)
                return
            self.add(str(hits), row)


def _speed(wind: Wind, shown: Shown, hits_term: str, hits: int, direction: float,
           factor: float) -> int:
    """The speed shown for a wind of ``direction`` whose two draws both come up ``factor``."""
    bindings = {hits_term: hits, DIRECTION: direction, str(wind.factor_term): factor}
    x = run_rule(str(wind.x), bindings=bindings)
    y = run_rule(str(wind.y), bindings=bindings)
    return whole(run_rule(str(shown.expression), bindings={WIND_X: x, WIND_Y: y}))
