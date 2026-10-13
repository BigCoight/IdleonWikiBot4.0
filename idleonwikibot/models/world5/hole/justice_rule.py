"""How the Justice monument picks its next case."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.base import Model


class JusticeRule(Model):
    """The ``justice_rules`` code fact: the picker's picks and redraws, and the changes cases make.

    Each test is an atom (``facts.world5.hole.justice_rules``): a currency by
    its letter, a mark by its name, the case drawn, the speaker, the verdict, a
    chance as the game's expression.
    """

    #: Each currency letter and the screen slot it is kept in.
    letters: dict[str, int]
    #: Every this many cases heard, the harbinger's case is picked.
    every: int
    #: Each pick: ``cases`` or ``from``/``to``, and ``when``, its tests.
    picks: list[dict[str, Any]]
    #: Each redraw: a case drawn while all of ``when`` holds is drawn again.
    redraws: list[dict[str, Any]]
    #: Each change to a currency (``stat``, a letter) or a mark: the value, and ``when``.
    changes: list[dict[str, Any]]

    def render(self) -> str:
        return f"{len(self.picks)} picks, {len(self.redraws)} redraws, {len(self.changes)} changes"
