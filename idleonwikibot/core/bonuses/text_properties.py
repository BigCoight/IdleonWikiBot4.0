"""What must hold on every account if a bonus does what its text says.

The property is read from the text and the figure it shows, and never from the
code: a property that knew the code's formula would repeat the code's fault and
pass. :func:`property_of` turns a common wording into one; a text no wording fits
gives none, and the caller lists it.

**A percentage is judged where it is printed.** ``+100% Max Charge`` beside a screen
that prints charge as a percentage means a hundred more of what is printed. Beside
a plain number it is a part of some sum the text does not name: the number must rise
by no more than the whole figure, and by as much as another bonus with the same
words raises it. Without such a peer its share is told, not judged.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from enum import StrEnum

from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants import bot_parameter

#: How far a ratio may stray: the game rounds many of its totals down.
CLOSE = bot_parameter(1e-3, why="the rounding a ratio of two of the game's totals may carry")

#: How far a share of draws may stray: one draw of the two hundred a chance is asked with, and rounding.
ONE_DRAW = bot_parameter(6e-3, why="one of the evenly spaced draws may fall on either side of the chance")


class Kind(StrEnum):
    TIMES = "multiplies it by the figure"
    MORE = "raises it by the figure's percentage"
    #: For a number whose sum holds nothing else on the account it is judged on.
    WHOLE = "raises it by all of the figure's percentage"
    CHEAPER = "takes the figure's percentage off"
    FLAT = "adds the figure to it"
    CHANCE = "happens in the figure's percentage of the draws more"
    GROWS = "is worth more than the level before"
    SAME = "leaves it as it is"


@dataclass(frozen=True, slots=True)
class Property:
    kind: Kind
    amount: float

    def problem(
        self, without: float, having: float, *, peer: float | None = None, printed_as_percent: bool = False
    ) -> str:
        """What is wrong with the two numbers, or an empty text.

        Args:
            without: The number on the account without the bonus.
            having: The same with it, nothing else changed.
            peer: The number with another bonus of the same words in its place.
            printed_as_percent: Whether the screen prints this number, in whole points, with a percent sign.
        """
        if self.kind is Kind.MORE and printed_as_percent:
            rise = having - without
            near = abs(rise - self.amount) < 1 + CLOSE * self.amount
            return "" if near else f"{rise:.6g} points, where the text says {self.amount:.6g}"
        if self.kind in _BY_DIFFERENCE:
            return self._difference(having - without)
        if without == 0:
            return "" if having > 0 else "still 0"
        share = having / without
        if self.kind is Kind.TIMES:
            return _unless(share, self.amount)
        if self.kind is Kind.WHOLE:
            return _unless(share, 1 + self.amount / 100)
        if self.kind is Kind.CHEAPER:
            return _unless(share, 1 - self.amount / 100)
        if share <= 1:
            return "does not rise"
        if share > 1 + self.amount / 100 + CLOSE:
            return _unless(share, 1 + self.amount / 100)
        if peer is not None and abs(having - peer) > CLOSE * (peer - without):
            part = (having - without) / (peer - without) if peer != without else 0
            return f"{part:.4g} of what another bonus with the same words adds"
        return ""

    def _difference(self, rise: float) -> str:
        if self.kind is Kind.GROWS:
            return "" if rise > 0 else "adds nothing"
        if self.kind is Kind.SAME:
            return "" if rise == 0 else f"changes by {rise:.6g}, which the text does not say"
        wanted = self.amount / 100 if self.kind is Kind.CHANCE else self.amount
        near = abs(rise - wanted) <= max(CLOSE * abs(wanted), ONE_DRAW if self.kind is Kind.CHANCE else 0)
        return "" if near else f"{rise:.6g} more, where the text says {wanted:.6g}"


class Reading(StrEnum):
    """A second plain reading of a text. The game on the other reading is no fault of the code: only its maker can say which was meant."""

    #: ``1.05x`` beside another ``1.05x`` in one sum: 1.10x, not 1.1025x.
    ADDED = "the multipliers of one kind add up, and their sum multiplies"
    #: ``-50% cost`` as a price divided by 1.50.
    DIVIDED = "the price is divided by 1 and the percentage"
    #: ``1.5x, applied twice`` as 3x, or ``1.25x each level`` as 2x at the fourth.
    REPEATED = "each time gives the figure again, instead of multiplying by it again"

    def holds(self, stated: Property, without: float, having: float, amount: float = 0) -> bool:
        """Whether the two numbers are right on this reading. ``amount`` is what the bonus comes to on it, as a multiplier, where the figure alone does not say."""
        if without <= 0:
            return False
        share = having / without
        if self is Reading.ADDED:
            return 1 < share < (stated.amount if stated.kind is Kind.TIMES else 1 + stated.amount / 100) + CLOSE
        wanted = amount or 1 / (1 + stated.amount / 100)
        if self is Reading.DIVIDED:
            # Another bonus in the same divisor leaves this one a smaller part, never a larger one.
            return wanted - CLOSE < share < 1
        return not _unless(share, wanted)


#: The kinds that are judged by what is added, not by the share.
_BY_DIFFERENCE = frozenset({Kind.FLAT, Kind.CHANCE, Kind.GROWS, Kind.SAME})


def _unless(found: float, wanted: float) -> str:
    if abs(found - wanted) <= CLOSE * max(1.0, abs(wanted)):
        return ""
    return f"{found:.6g} times, where the text says {wanted:.6g}"


#: The wordings, tried in order. Each has one figure.
_WORDINGS = (
    (re.compile(r"(\d+(?:\.\d+)?)%\s+cheaper", re.IGNORECASE), Kind.CHEAPER),
    (re.compile(r"^-(\d+(?:\.\d+)?)%.*\bcosts?\b", re.IGNORECASE), Kind.CHEAPER),
    (re.compile(r"(?<![\w.])(\d+(?:\.\d+)?)x(?!\w)", re.IGNORECASE), Kind.TIMES),
    (re.compile(r"^\+?(\d+(?:\.\d+)?)%"), Kind.MORE),
)


def property_of(text: str) -> Property | None:
    """The property a text states, its figure already filled in; None when no wording fits."""
    plain = spaced(text).strip()
    for wording, kind in _WORDINGS:
        found = wording.search(plain)
        if found:
            return Property(kind, float(found.group(1)))
    return None
