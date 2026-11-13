"""One thing that changed inside a rule, and the one way it is spelled."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.diff import fragment_parser, reading
from idleonwikibot.core.logic.tokens import (
    balanced,
)


def said(reading: str, places: int) -> str:
    """One reading with its place count, spelled the one way every renderer uses.

    **"in 9 places", never "9 times".** The number counts positions in the rule,
    and the rule printed under the bullet shows every one of them; *times* reads
    as a count of things the game did, which is what makes `BoatUpgCostQty` say
    nine when the game changed three cost branches.

    Assembled in one place because a count is content. Three renderers each
    appending their own wording is how they come to disagree, and the terminal
    was about to say `9 times` under a page saying `in 9 places`.
    """
    return reading if places < 2 else f"{reading}, in {places} places"


@dataclass(frozen=True, slots=True)
class TermEdit:
    """One thing that actually changed inside a rule."""

    #: ``added``, ``removed``, ``retuned`` or ``moved``.
    kind: str
    before: str = ""
    after: str = ""
    #: How many places in the rule this same edit was found in. A conditional
    #: bonus is written into both arms of a ternary, so the compiler produces
    #: it twice and the two are one event.
    repeats: int = 1
    #: The reading, where the structural route worked it out from the edit's
    #: place in the rule (a branch, a gate, a factor) rather than from the
    #: fragment alone. Empty for the token route's edits.
    told: str = ""

    @property
    def isolated(self) -> bool:
        """Whether both sides of this edit are whole terms.

        A run of changed tokens can be a slice through the middle of an
        expression, and a fragment whose brackets do not close is not a term --
        see :func:`tokens.balanced`.

        **Bracket balance is not enough once the fragment holds a keyword.**
        `if Spelunk("ShopUpgBonus", 51, 0) >= 1 then 1000000000000000000000
        else` closes every bracket it opens and is plainly half a statement.
        Measured over the archive's 48 adjacent pairs: 70 balanced fragments
        hold one of the rewriter's own words, and **52 of them are a slice
        through a branch** -- so a fragment holding a word is a term only when
        it parses as a whole conditional clause (:func:`fragment_parser.parse`).
        """
        return all(
            balanced(side)
            and not reading.bare_arithmetic(side)
            and (not reading.holds_word(side) or fragment_parser.parse(side) is not None)
            for side in (self.before, self.after)
            if side
        )

    @property
    def times(self) -> str:
        """How this edit's own repeat count would read. **Nothing prints it.**

        `repeats` is the term matcher's count and the pages print
        :func:`said`'s, which is counted off the marked rule a reader can check
        it against. The two agree wherever the marking has a run that is this
        fragment, and ``tests/test_diffs.py`` holds them to it -- which is why
        this is kept rather than deleted: a second opinion nobody prints is
        exactly what a cross-check is.
        """
        if self.repeats < 2:
            return ""
        return ", twice" if self.repeats == 2 else f", {self.repeats} times"

    def describe(self) -> str:
        if self.kind == "added":
            return f"added    {self.after}"
        if self.kind == "removed":
            return f"removed  {self.before}"
        if self.kind == "moved":
            return f"moved    {self.before}  ->  {self.after}"
        return f"retuned  {self.before}  ->  {self.after}"

    @property
    def maths(self) -> str:
        """The fragment itself, spaced the way the game's own text is written."""
        if self.kind in ("retuned", "moved"):
            return f"{reading.tidy(self.before)}  ->  {reading.tidy(self.after)}"
        return reading.tidy(self.after or self.before)

    def read(self) -> str | None:
        """What this edit did, in a sentence, or None if it has no settled one.

        None is a result, not a failure: the caller prints the fragment as it
        stands and counts it. A rule restructured wholesale comes out of the
        term matcher as a run of broken slices, and there is no honest sentence
        for half of an expression.
        """
        if self.told:
            return self.told
        if self.kind == "retuned":
            said = reading.retuned(self.before, self.after)
        elif self.kind == "moved":
            said = reading.moved(self.before, self.after)
        else:
            said = reading.read(self.after or self.before)
        # No count here. A fragment does not know its neighbours; the rule
        # printed under the bullet does. The number is counted off the marking
        # in `changelog._rule_line`, so it and the marks a reader counts are one
        # computation.
        return said

    @property
    def beneath(self) -> tuple[str, ...]:
        """Lines that go under the reading, one read of the game each.

        Filled for a conditional clause, which is a branch rather than a term
        and has no one-line maths to print. Empty for everything else.
        """
        return reading.beneath(self.after or self.before)

    def lines(self, places: int = 0) -> list[str]:
        """This edit as it is printed: the reading, then the maths under it.

        The maths is printed either way. A reading is a way into the fragment
        and not a replacement for it: a reader checking the page against the
        bundle needs the expression.

        Args:
            places: How many places in the rule this fragment sits in, counted
                off the marking by :meth:`RuleChange.occurrences`. Passed in
                rather than read off ``repeats`` so that this and a changelog
                page cannot print two different numbers for one edit.
        """
        sentence = self.read()
        if sentence is None:
            return [f"{self.kind.title():8} {self.maths}"]
        sentence = said(sentence, places)
        under = self.beneath
        if under:
            return [f"{self.kind.title():8} {sentence}"] + [
                f"             {line}" for line in under
            ]
        return [f"{self.kind.title():8} {sentence}", f"           {self.maths}"]
