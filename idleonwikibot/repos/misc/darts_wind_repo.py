"""The wind Throwy Darts can roll, by scoring hits, run from its code."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.models.misc.darts_wind import DartsWind
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The code fact holding the minigame's rules.
FACT = "darts_rules"

#: The scoring hits the rows run to: far enough for the wind to near its limit.
HITS_RUN = 300

#: How the wind's roll writes the direction it drew, and the drawing the two
#: components it set.
DIRECTION, WIND_X, WIND_Y = "this._DN", "this._GenINFO[152]", "this._GenINFO[153]"


class DartsWindRepo(Repository[DartsWind]):
    """One row per wind change up to :data:`HITS_RUN` scoring hits, keyed by the hits.

    The roll's own expressions are run with the hit count bound. **The speed's
    range is the two draws' extremes**: each component is ``30 · factor · f`` at
    the direction's cosine or sine, with ``factor`` drawn for each between the
    draw's bounds, so the length of the wind is ``30 · factor · f`` exactly when
    the two draws agree and lies between those lengths otherwise. The direction
    is ``randomInt(low, high)``, both bounds inclusive.
    """

    sections = (FACTS,)
    category = "Misc"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        wind, shown, hits_term = found["wind"], found["shown"], str(found["hits"])
        every = int(wind["every"])
        for hits in range(every, HITS_RUN + 1, every):
            try:
                low = run_rule(str(wind["direction_low"]), bindings={hits_term: hits})
                high = run_rule(str(wind["direction_high"]), bindings={hits_term: hits})
                speeds = [
                    _speed(wind, shown, hits_term, hits, float(low), float(wind[bound]))
                    for bound in ("factor_low", "factor_high")
                ]
                row = DartsWind(
                    hits=hits,
                    every=every,
                    new_wind_chance=wind["new_wind_chance"],
                    speed_low=min(speeds),
                    speed_high=max(speeds),
                    direction_low=low,
                    direction_high=high,
                )
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"{type(self).__name__}: {hits} hits: {error}")
                return
            self.add(str(hits), row)


def _speed(wind: dict[str, Any], shown: dict[str, Any], hits_term: str, hits: int, direction: float,
           factor: float) -> int:
    """The speed shown for a wind of ``direction`` whose two draws both come up ``factor``."""
    bindings = {hits_term: hits, DIRECTION: direction, str(wind["factor_term"]): factor}
    x = run_rule(str(wind["x"]), bindings=bindings)
    y = run_rule(str(wind["y"]), bindings=bindings)
    return int(run_rule(str(shown["expression"]), bindings={WIND_X: x, WIND_Y: y}))
