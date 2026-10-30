"""A declared stepped rule run over a range the page chose: a grid of steps, declared in the subject.

The game holds a rule and the save slot one step sets (a `Stepped` repository); how far a page lists
it (opals 1 to 18, villager levels to 199) is the bot's choice, declared beside the subject as a
``bot_parameter``. A `Sampled` names the repositories and the steps, and is a table's source as a
repository is. It is built for the build being sent and never exported.

A step the rule refuses is reported on its repository, and that series is left out.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.declared import SteppedRepo


class Sample(Model):
    """One step: the step as the page numbers it, then each rule's figure there."""

    at: int
    values: list[float]


class Series(Model):
    """One row's steps, keyed as the repositories' rows."""

    key: str
    steps: list[Sample]


def page_rows(start: int, stop: int, *, why: str) -> range:
    """The steps a page lists of a quantity the game sets no end to (``range(start, stop)``), with the
    page's reason: what it lists and why there. A count the game holds is read, and a cap it sets is a
    fact, instead."""
    return range(start, stop)


@dataclass(frozen=True)
class Sampled:
    """Stepped rules run at every step of a range the page chose.

    Args:
        runs: The `Stepped` repositories each step runs, in order; with a source, keyed alike.
        steps: The steps, as the page numbers them.
        offset: What a step sets the slot to is its number less this (the page numbers from 1, the
            save from 0).
    """

    runs: tuple[type[SteppedRepo], ...]
    steps: range
    offset: int = 0

    def series(self, source: Source) -> list[Series]:
        """Each row's steps, read from ``source``'s build, in the first run's row order."""
        repositories = [source.repo(one) for one in self.runs]
        out = []
        for key, _row in repositories[0].items():
            rows = [(repository, repository.get(key)) for repository in repositories]
            try:
                steps = [Sample(at=at, values=[repository.value_at(row, at - self.offset)
                                               for repository, row in rows if row is not None])
                         for at in self.steps]
            except RuleRefused as error:
                repositories[0].refused(f"row {key}", error)
                continue
            out.append(Series(key=key, steps=steps))
        return out

    def rows(self, source: Source) -> list[Sample] | list[Series]:
        """The steps where the rules run once, else each row's series."""
        found = self.series(source)
        return found[0].steps if len(found) == 1 and self.runs[0].stepped.over is None else found

