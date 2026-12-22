"""The caps the game puts on bonuses: see ``facts/plumbing/rules/bonus_caps.py``."""

from __future__ import annotations

from typing import Literal

from idleonwikibot.models._core.base import Model


class CapRule(Model):
    """Code as the bundle writes it, to be run."""

    inputs: list[str]
    expression: str


class CappedCode(Model):
    """``min(cap, expression)`` or ``max(cap, expression)``, where the expression reads a value by a written key."""

    #: ``min`` holds the expression at most the cap; ``max`` at least the cap.
    bound: Literal["min", "max"]
    #: The cap; None where other bonuses raise it (``raised``).
    cap: float | None = None
    #: A cap that is a number with what adds to it.
    raised: CapRule | None = None
    rule: CapRule


class OwnCap(Model):
    """A cap a branch puts on one upgrade's own amount where it computes it."""

    block: str
    key: str
    number: int
    cap: float

    class Meta:
        hide = ("block", "key")


class Doubler(Model):
    """What an upgrade's doubler multiplies its amount by, at most, and the save list that
    holds the doubled upgrades."""

    list: int
    times: float


class BonusCaps(Model):
    """The ``bonus_caps`` record."""

    caps: list[CappedCode]
    own: list[OwnCap]
    #: Each system's doubler, by ``<block>.<key>`` of the branch it doubles.
    doublers: dict[str, Doubler]
