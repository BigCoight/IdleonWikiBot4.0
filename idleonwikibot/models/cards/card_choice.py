"""The card a chain of tests on a number gives: a trap's for its critter, a Worship battle's for its totem."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class CardArm(Model):
    """One arm of the chain: its test, and the card it gives.

    The test is ``number < below`` or ``number == only``; the last arm has
    neither. The card is ``card``, or ``prefix`` with the number (plus
    ``offset``) after it.
    """

    kind: str
    below: int | None = None
    only: int | None = None
    prefix: str | None = None
    offset: int | None = None
    card: str | None = None

    def takes(self, number: int) -> bool:
        """Whether the chain stops at this arm for ``number``."""
        if self.below is not None:
            return number < self.below
        if self.only is not None:
            return number == self.only
        return True

    def gives(self, number: int) -> str:
        """The card's id this arm writes for ``number``."""
        if self.card is not None:
            return self.card
        return f"{self.prefix}{number + (self.offset or 0)}"


class CardChain(Model):
    """A chain read arm by arm, in the code's order."""

    arms: list[CardArm]

    def card(self, number: int) -> str:
        """The card's id the chain gives for ``number``: the first arm that takes it."""
        return next(arm.gives(number) for arm in self.arms if arm.takes(number))


class TrapCards(CardChain):
    """A trap's chain, on the critter's id with ``prefix`` cut."""

    prefix: str

    def number_of(self, critter: str) -> int | None:
        """The critter's number, as the trap reads it from its id; None where it is not a number."""
        rest = critter.replace(self.prefix, "")
        return int(rest) if rest.isdigit() else None


class CardChoicesRecord(Model):
    """The ``card_choices`` record."""

    trap: TrapCards
    worship: CardChain
