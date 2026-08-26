"""How a tome line's score grows with the value behind it."""

from __future__ import annotations

from enum import StrEnum


class TomeScaling(StrEnum):
    """The scaling shapes `Tome`'s third column selects, as 3.0 named them.

    The game writes a number, 0 to 4. These names are 3.0's reading and nothing
    in the bundle confirms them, so the section and column are on the developer
    question list -- but a five-value enum with names is more use to a reader
    than a bare integer, and a value outside it is reported rather than accepted.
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
