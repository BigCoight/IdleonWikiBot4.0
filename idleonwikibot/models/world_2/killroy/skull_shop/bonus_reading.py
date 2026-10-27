"""Whether the code that uses a bonus applies what the bonus's screen prints."""

from __future__ import annotations

from enum import StrEnum


class BonusReading(StrEnum):
    """How one reader of a bonus stands against the figure the game shows for it.

    A shop prints a bonus as a multiplier (``1.44x``) or a percentage
    (``+7.15%``); each function that uses the value writes its own term around
    it. :attr:`Agrees` is a reader that applies the printed figure;
    :attr:`Disagrees` one that applies something else -- a multiplier read as
    a percentage, so ``1.44x`` becomes ``×1.0144``. **A disagreement is the
    game's, published as found**: the reader is what the game does.
    """

    #: The reader applies the figure the screen prints.
    Agrees = "Agrees"
    #: The reader applies another figure than the one printed.
    Disagrees = "Disagrees"
    #: The screen says nothing this reader's use can be held to: the Gallery
    #: offer's Lv2 podiums, which its text does not mention.
    Unstated = "Unstated"
