"""How the Justice monument picks its next case."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model


class JusticeTest(Model):
    """One test (an atom, ``facts.world_5.the_caverns.monuments.justice_rules``): the keys its kind sets, the rest unset.

    ``all`` holds tests that must all pass; ``not`` tests of which none may.
    """

    every: int | None = None
    at: int | None = None
    stat: str | None = None
    op: str | None = None
    value: int | None = None
    chance: str | None = None
    mark: str | None = None
    held: bool | None = None
    heard: str | None = None
    case: str | None = None
    plus: str | None = None
    verdict: int | None = None
    npc: int | None = None
    all: list[JusticeTest] | None = None
    not_: list[JusticeTest] | None = Field(default=None, alias="not")


class JusticePick(Model):
    """A pick: the cases it brings (``cases``, or ``from`` to ``to``) while all of ``when`` holds."""

    cases: list[int] | None = None
    from_: int | None = Field(default=None, alias="from")
    to: int | None = None
    when: list[JusticeTest]


class JusticeRedraw(Model):
    """A redraw: a case drawn while all of ``when`` holds is drawn again."""

    when: list[JusticeTest]


class JusticeChange(Model):
    """A change to a currency (``stat``, a letter) or a mark: the value, as the game's expression, and ``when``."""

    stat: str | None = None
    mark: str | None = None
    value: str
    when: list[JusticeTest]


class JusticeRule(Model):
    """The ``justice_rules`` code fact: the picker's picks and redraws, and the changes cases make.

    Each test is an atom (``facts.world_5.the_caverns.monuments.justice_rules``): a currency by
    its letter, a mark by its name, the case drawn, the speaker, the verdict, a
    chance as the game's expression.
    """

    #: Each currency letter and the screen slot it is kept in.
    letters: dict[str, int]
    #: Every this many cases heard, the harbinger's case is picked.
    every: int
    #: Each pick: ``cases`` or ``from``/``to``, and ``when``, its tests.
    picks: list[JusticePick]
    #: Each redraw: a case drawn while all of ``when`` holds is drawn again.
    redraws: list[JusticeRedraw]
    #: Each change to a currency (``stat``, a letter) or a mark: the value, and ``when``.
    changes: list[JusticeChange]

    def render(self) -> str:
        return f"{len(self.picks)} picks, {len(self.redraws)} redraws, {len(self.changes)} changes"
