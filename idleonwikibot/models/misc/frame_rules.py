"""Frames the game's code picks for an animation, in place of its sheet's own order."""

from __future__ import annotations

from idleonwikibot.models.base import Model


class FrameCheck(Model):
    """One place the code looks at an animation's frame and may set another.

    On any frame in ``at`` the code sets one of ``to``; a frame in ``to`` equal to
    the one it is on holds it there. Where ``keeps``, the code may also set
    nothing and the sheet goes on. It looks every ``every`` milliseconds, on
    every draw where ``every`` is 0, and on a click where None. An empty ``at``
    is one look ``every`` milliseconds after the check before it, on whatever
    frame then shows.
    """

    at: list[int]
    to: list[int]
    keeps: bool
    every: int | None


class FrameRule(Model):
    """The checks the code makes on one animation, named as the resource table names it."""

    animation: str
    checks: list[FrameCheck]


class FrameBob(Model):
    """An animation the code moves up and down: ``y = round(base + amplitude * s)``,
    where ``s = round(100 * sin(t)) / 100`` and ``t`` gains ``step`` degrees on
    every engine update of ``update_ms`` milliseconds."""

    animation: str
    amplitude: int
    step: int
    update_ms: int


class FrameSquash(Model):
    """An animation the code stretches: from ``rest`` it grows to ``out`` over
    ``out_ms`` (quadratic, slowing), then to ``back`` over ``back_ms``
    (quadratic, speeding), again every ``every_ms``. Each is ``[x, y]`` scale."""

    animation: str
    rest: list[float]
    out: list[float]
    out_ms: int
    back: list[float]
    back_ms: int
    every_ms: int


class FrameRules(Model):
    """Every frame rule, bob and squash the code applies to the NPCs and scenery."""

    rules: list[FrameRule]
    bobs: list[FrameBob]
    squashes: list[FrameSquash]
