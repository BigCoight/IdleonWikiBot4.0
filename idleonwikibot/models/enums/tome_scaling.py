"""How a tome line's score grows with the value behind it."""

from __future__ import annotations

from enum import StrEnum


class TomeScaling(StrEnum):
    """The scaling shapes `Tome`'s third column selects.

    The game writes a number, 0 to 4, and `Summoning.TomePCT` branches on it.
    **Each name is the shape of its branch**, with ``q`` the tome's quantity and
    ``v`` the line's total value::

        0  pow(1.7q / (q + v), 0.7)                     decay
        1  2.4 log(q) / (2 log(q) + v)                  decayLog
        2  min(1, q / v)                                linearToMax
        3  pow(1.2(6v - q) / (7v - q), 5), 0 past 5v    inverseDecay
        4  pow(2 min(v, q) / (min(v, q) + v), 0.7)      boundedDecay

    A number outside the five is reported and the line is published without a
    shape rather than dropped; `TomeLineRepo._scaling` says why.
    """

    Decay = "decay"
    DecayLog = "decayLog"
    LinearToMax = "linearToMax"
    InverseDecay = "inverseDecay"
    BoundedDecay = "boundedDecay"


#: The game's number for each, by position.
BY_INDEX = (
    TomeScaling.Decay,
    TomeScaling.DecayLog,
    TomeScaling.LinearToMax,
    TomeScaling.InverseDecay,
    TomeScaling.BoundedDecay,
)
