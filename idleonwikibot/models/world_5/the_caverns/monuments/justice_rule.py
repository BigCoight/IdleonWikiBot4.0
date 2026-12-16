"""How the Justice monument picks its next case."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.arithmetic import compare
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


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

    @property
    def on_case(self) -> bool:
        """Whether the test is on the drawn case's own number (``case`` with no ``plus``)."""
        return self.case is not None and self.plus is None

    def holds_for(self, case: int) -> bool:
        """Whether a test on the case's own number holds for case ``case``."""
        if self.case is None or self.value is None:
            return False
        if self.case in ("==", "!="):
            return (case == self.value) == (self.case == "==")
        return compare(case, self.value, self.case)


class JusticePick(Model):
    """A pick: the cases it brings (``cases``, or ``from`` to ``to``) while all of ``when`` holds."""

    cases: list[int] | None = None
    from_: int | None = Field(default=None, alias="from")
    to: int | None = None
    when: list[JusticeTest]

    def brings(self, case: int) -> bool:
        """Whether the pick can bring case ``case``: it names it, or its range holds it."""
        low = case + 1 if self.from_ is None else self.from_
        high = case - 1 if self.to is None else self.to
        return case in (self.cases or []) or low <= case <= high


def about(case: int, when: list[JusticeTest]) -> list[JusticeTest] | None:
    """``when``'s tests other than those on the case's own number, where some test it and all of those hold
    for case ``case``; None otherwise."""
    own = [one for one in when if one.on_case]
    if not own or not all(one.holds_for(case) for one in own):
        return None
    return [one for one in when if not one.on_case]


class JusticeRedraw(Model):
    """A redraw: a case drawn while all of ``when`` holds is drawn again."""

    when: list[JusticeTest]


class JusticeChange(Model):
    """A change to a currency (``stat``, a letter) or a mark: the value, as the game's expression, and ``when``."""

    stat: str | None = None
    mark: str | None = None
    value: str
    when: list[JusticeTest]

    def under(self, when: list[JusticeTest]) -> JusticeChange:
        """The change under tests ``when`` in place of its own (a case's, its tests on the case left out)."""
        return JusticeChange(stat=self.stat, mark=self.mark, value=self.value, when=when)

    def numbered(self, at: int) -> JusticeLooseChange:
        """The change as the ``at``-th of those no one case makes."""
        return JusticeLooseChange(at=at, stat=self.stat, mark=self.mark, value=self.value, when=self.when)


class JusticeLooseChange(JusticeChange):
    """A Justice change no one case makes (a speaker's arrival, a mark held, each case), numbered from 1."""

    at: Count

    class Meta:
        match_on = "at"

    def render(self) -> str:
        return f"{self.at}: {self.stat or self.mark} = {self.value}"


class JusticeAppearance(Model):
    """A pick that can bring a case: the tests it holds under."""

    when: list[JusticeTest]


class JusticeVerdict(Model):
    """How the picker treats a case: ``appears``, the picks that can bring it (none: drawn at random among the
    rest); ``redrawn``, the tests under which a draw of it is drawn again (an empty one: always); ``changes``,
    what a verdict on it changes beyond its own effects, each with its other tests."""

    index: Count
    appears: list[JusticeAppearance] = []
    redrawn: list[list[JusticeTest]] = []
    changes: list[JusticeChange] = []

    class Meta:
        hide = ("index",)
        match_on = "index"

    def render(self) -> str:
        return f"case {self.index}: {len(self.appears)} picks, {len(self.redrawn)} redraws"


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

    def verdict(self, case: int) -> JusticeVerdict:
        """How the picker treats case ``case``."""
        return JusticeVerdict(
            index=case,
            appears=[JusticeAppearance(when=pick.when) for pick in self.picks if pick.brings(case)],
            redrawn=[rest for one in self.redraws if (rest := about(case, one.when)) is not None],
            changes=[one.under(rest) for one in self.changes if (rest := about(case, one.when)) is not None],
        )

    def loose(self) -> list[JusticeLooseChange]:
        """The changes no one case makes, numbered from 1."""
        return [one.numbered(at) for at, one in enumerate(
            (one for one in self.changes if not any(test.on_case for test in one.when)), start=1)]

    def render(self) -> str:
        return f"{len(self.picks)} picks, {len(self.redraws)} redraws, {len(self.changes)} changes"
