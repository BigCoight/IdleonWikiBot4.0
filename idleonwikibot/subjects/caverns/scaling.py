"""The Caverns' growing costs and targets: one rule each, a row per step.

Every table here is a rule of ``Holes`` evaluated at each step, ported and
checked against the rule's own text by the suite
(``tests/test_wiki_caverns.py``). A step is the count the rule reads from the
save -- opals already taken, waves already beaten -- and the article numbers
its rows from it as shown below.

**Each figure is the one the screen draws**, which is not always the rule's
value:

- the Dawg Den's next-opal score and a Bravery wave's HP are drawn through
  ``CommaNotation``, which rounds: published rounded;
- the bell's ping cost is drawn through ``NotateNumber``, which floors below
  a thousand and rounds up to its notation above: published floored;
- the well's opal cost is floored by the rule below 1e9; Gloomie kills and
  Monarch HP are whole already. Published to the nearest whole.

Every multiplier that reads a save beyond the step is left out.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from typing import Any


def well_opal_cost(taken: int) -> float:
    """``WellOpal_cost``: gravel for the next opal, ``taken`` opals in."""
    if taken == 1:
        return 6
    if taken == 2:
        return 60
    cost = (1 + 3 * taken + taken**2) * (3.5 + taken / 10) ** taken
    return math.floor(cost) if cost < 1e9 else cost


def hound_opal_score(taken: int) -> float:
    """``HoundNextOpalScoreReq``: the Dawg Den score for the next opal."""
    return 12 * (150 + (30 + taken) * taken) * 1.5**taken


def bravery_wave_hp(beaten: int) -> float:
    """``Bravery_MonsterHP``: the HP of the wave after ``beaten`` waves."""
    return (10 + 15 * beaten) * 1.3**beaten


def bell_ping_cost(taken: int) -> float:
    """``BellEXPreq(1)``: what the next ping costs, ``taken`` opals in."""
    return float((10 + (10 * taken + taken**2.5)) * 1.75**taken)


def gloomie_kills(taken: int) -> float:
    """``MushKillsLeft`` before any kills: Gloomies to defeat for the next opal."""
    return 5000 * 3.4**taken


def monarch_hp(taken: int) -> float:
    """``MonarchHP``: the Monarch's HP, ``taken`` opals in."""
    return 100000000000 * 7.5**taken


def _half_up(value: float) -> int:
    """JavaScript's ``Math.round``: halves go up."""
    return math.floor(value + 0.5)


#: Name -> (first row as the article numbers it, last row, the step a row
#: reads, the figures drawn per row). The step is the row number less the
#: offset the article counts from.
_GRIDS: dict[str, tuple[int, int, int, tuple[Callable[[int], float | int], ...]]] = {
    "wellOpals": (1, 18, 1, (lambda n: _half_up(well_opal_cost(n)),)),
    "houndOpals": (1, 50, 1, (lambda n: _half_up(hound_opal_score(n)),)),
    "braveryWaves": (1, 100, 1, (lambda n: _half_up(bravery_wave_hp(n)),)),
    "bellPings": (0, 29, 0, (lambda n: math.floor(bell_ping_cost(n)),)),
    "gloomieOpals": (0, 20, 0, (
        lambda n: _half_up(gloomie_kills(n)),
        lambda n: _half_up(monarch_hp(n)),
    )),
}


def grid_rows() -> dict[str, list[dict[str, Any]]]:
    """Every grid, a row per step: ``at`` as the article numbers it, then the figures."""
    return {
        name: [
            {"at": at, "values": [figure(at - offset) for figure in figures]}
            for at in range(first, last + 1)
        ]
        for name, (first, last, offset, figures) in _GRIDS.items()
    }
