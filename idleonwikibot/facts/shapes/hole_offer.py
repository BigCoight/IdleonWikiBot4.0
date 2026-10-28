"""One literal of a selection and what it would be as a hole, as the capture
page sends it back.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.holes import Chance, HoleType, Int, Number, Text, Words
from idleonwikibot.facts.shapes.values import ValueMismatch, dug, number, table


@dataclass
class HoleOffer:
    """One literal of the selection, and what it would be as a hole."""

    start: int
    end: int
    #: The literal as the code writes it.
    code: str
    value: float | str
    hole: bool
    name: str
    type: str
    low: float | None = None
    high: float | None = None

    def hole_type(self) -> HoleType:
        """The declared type this offer stands for.

        Raises:
            ValueError: If the type is not one the library has.
        """
        if self.type == "Int":
            return Int(None if self.low is None else int(self.low), None if self.high is None else int(self.high))
        if self.type == "Number":
            return Number(self.low, self.high)
        if self.type == "Chance":
            return Chance()
        if self.type == "Text":
            return Text()
        if self.type == "Words":
            return Words(" ")
        raise ValueError(f"no hole type {self.type!r}")


def _bound(one: Json, key: str) -> float | None:
    given = table(one).get(key)
    return None if given is None else number(given)


def hole_offer(one: Json) -> HoleOffer:
    """The offer the page sent back for one literal."""
    value = table(one)["value"]
    if not isinstance(value, int | float | str):
        raise ValueMismatch(f"value is not a number or text: {str(value)[:60]}")
    return HoleOffer(
        start=dug(one, int, "start"), end=dug(one, int, "end"), code=dug(one, str, "code"), value=value,
        hole=dug(one, bool, "hole"), name=dug(one, str, "name"), type=dug(one, str, "type"),
        low=_bound(one, "low"), high=_bound(one, "high"),
    )
