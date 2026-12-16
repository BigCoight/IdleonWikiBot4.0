"""A declared stepped rule run over a range the page chose: a grid of steps, declared in the subject.

The game holds a rule and the save slot one step sets (a `SteppedRepo`); how far a page lists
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
    fact, instead.

    Reads:
        The first and stop step of a range the game sets no end to, and the page's reason for it.
    Gives:
        The range a `Sampled` runs over, its reason counted with the bot's own numbers.
    Use when:
        A sampled table needs an end and the game gives none.
    Not when:
        The game caps the input (read the cap: a fact, or ``pending(..., why="fact: ...")``).
    Example:
        ``VILLAGER_LEVELS = d.page_rows(1, 200, why="Module:Caverns lists villager levels 1 to 199; ...")``.
    """
    return range(start, stop)


@dataclass(frozen=True)
class Sampled:
    """Stepped rules run at every step of a range the page chose.

    Args:
        runs: The `SteppedRepo` repositories each step runs, in order; with a source, keyed alike, and
            without one, each its one row.
        steps: The steps, as the page numbers them; the first run's own (`SteppedRepo.steps`, a count the
            game caps) where none are given.
        offset: What a step sets the slot to is its number less this (the page numbers from 1, the
            save from 0).

    Reads:
        `SteppedRepo` repositories and the range of steps a page lists (`page_rows`, or the rule's own).
    Gives:
        One row per step and rule (``steps``), or per series (a grid's rows).
    Use when:
        A page tabulates stepped rules over a range.
    Not when:
        The table is a repository's rows as they stand (a repository in `Table`).
    Example:
        ``d.Table(d.Sampled((the_caverns.VillagerExpRepo,), VILLAGER_LEVELS), key="key")``.
    """

    runs: tuple[type[SteppedRepo], ...]
    steps: range | None = None
    offset: int = 0

    def __post_init__(self) -> None:
        if self.steps is None and self.runs[0].steps is None and self.runs[0].bought_while is None:
            raise TypeError(f"{self.runs[0].__name__} declares no steps; give the page's (page_rows)")

    def series(self, source: Source) -> list[Series]:
        """Each row's steps, read from ``source``'s build, in the first run's row order."""
        repositories = [source.repo(one) for one in self.runs]
        out = []
        for key, _row in repositories[0].items():
            rows = [(repository, repository.get(key) if repository.declared.over else next(iter(repository.as_list), None))
                    for repository in repositories]
            try:
                steps = [Sample(at=at, values=[repository.value_at(row, at - self.offset)
                                               for repository, row in rows if row is not None])
                         for at in self._steps(repositories[0])]
            except RuleRefused as error:
                repositories[0].refused(f"row {key}", error)
                continue
            out.append(Series(key=key, steps=steps))
        return out

    def _steps(self, first: SteppedRepo) -> range:
        """The page's steps, else the first run's capped ones."""
        if self.steps is not None:
            return self.steps
        found = first.counted_steps()
        if found is None:
            raise TypeError(f"{self.runs[0].__name__} declares no steps")
        return found

    def rows(self, source: Source) -> list[Sample] | list[Series]:
        """The steps where the rules run once, else each row's series."""
        found = self.series(source)
        return found[0].steps if len(found) == 1 and self.runs[0].declared.over is None else found

