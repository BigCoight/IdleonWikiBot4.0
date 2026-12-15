"""The caps the game puts on upgrade amounts: see ``facts/plumbing/rules/upgrade_caps.py``."""

from __future__ import annotations

from typing import Literal

from idleonwikibot.models._core.base import Model


class CappedCall(Model):
    """One call a capped expression makes: ``<block>("<key>", number, 0)``; ``number`` None
    where it passes none."""

    block: str
    key: str
    number: int | None

    class Meta:
        hide = ("block", "key")


class CapRule(Model):
    """The capped expression, as the bundle writes it, to be run."""

    inputs: list[str]
    expression: str


class UpgradeCap(Model):
    """``min(cap, expression)`` or ``max(cap, expression)``, where the expression reads an upgrade."""

    #: ``min`` holds the expression at most ``cap``; ``max`` at least ``cap``.
    bound: Literal["min", "max"]
    cap: float
    rule: CapRule
    #: The upgrades it reads, in the code's order.
    calls: list[CappedCall]
    #: Every other keyed call it makes: the bonuses that share the cap.
    others: list[CappedCall]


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


class UpgradeCaps(Model):
    """The ``upgrade_caps`` record."""

    caps: list[UpgradeCap]
    own: list[OwnCap]
    #: Each system's doubler, by ``<block>.<key>`` of the branch it doubles.
    doublers: dict[str, Doubler]
