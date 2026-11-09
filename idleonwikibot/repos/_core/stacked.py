"""Stacked repositories: one table of things of several kinds, each kind added by a part of its own.

A system can list things of several kinds in one table: what the game places in an
area is its enemy, its NPCs, its skilling nodes, its bosses, its portals. Each kind
is a **part** repository of its own, holding that kind's rule and building rows of
the one model they share, so a break stays contained to its kind. A :class:`Stacked`
repository declares their union, and is what the changelog, History and the wiki's
subjects read. The parts stay in the export as building blocks; the changelog files
no page for them.

The union is declared, never written by hand:

- ``parts`` names the part repositories in the order their rows stack; each part's
  rows keep their own order.
- ``order`` names the fields the stacked rows are then sorted by, stably, so one
  thing's rows from every part sit together (an area's, by its map) in the parts' order.
- the row's model, named by ``Stacked[...]``: each part's model is it, and the class
  refuses, when it is made, a part whose rows are another.

**Nothing is filled.** A part the build cannot build is a problem on the version,
and adds no rows; a key two parts hold is a problem, the first kept in the keyed view
and both in the ordered one.
"""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.loader import Loader


class AnyStacked(AnyRepository):
    """A stacked repository of any row model: the parts, read by what holds several."""

    #: The part repositories, in the order their rows stack.
    parts: ClassVar[tuple[type[AnyRepository], ...]] = ()
    #: The fields the stacked rows are sorted by, stably.
    order: ClassVar[tuple[str, ...]] = ()

    @classmethod
    def optional_dependencies(cls) -> dict[str, type[AnyRepository]]:
        stacked = {f"_part_{at}": one for at, one in enumerate(cls.parts)}
        return {**super().optional_dependencies(), **stacked}

    @classmethod
    def sources(cls) -> tuple[type[AnyRepository], ...]:
        """Every part."""
        return cls.parts


class Stacked[R: Model](Repository[R], AnyStacked):
    """The rows of every one of :attr:`parts`, each the ``R`` it names, sorted by :attr:`order`."""

    def __init_subclass__(cls, **kwargs: object) -> None:
        super().__init_subclass__()
        if not cls.parts:
            return  # a kind of stacked repository, declaring no part of its own
        row = cls.model_class()
        faults = [f"{one.__name__}'s rows are {one.model_class().__name__}, not {row.__name__}"
                  for one in cls.parts if one.model_class() is not row]
        if faults:
            raise TypeError(f"{cls.__name__}: " + "; ".join(faults))

    def build(self) -> None:
        loader = Loader.for_version(self.version)
        stacked: list[tuple[str | None, R]] = []
        for part in self.parts:
            if not part(self.version).sections_present():
                self.version.problem(f"{type(self).__name__}: {part.__name__} cannot be built on this build; its rows are missing")
                continue
            built = loader.get(part)
            keyed = {id(row): key for key, row in built.items()}
            stacked += [(keyed.get(id(row)), row) for row in built.as_list if self.is_row(row)]
        stacked.sort(key=self._ordered)
        for key, row in stacked:
            if key is None:
                self.append(row)
            else:
                self.add(key, row)

    def _ordered(self, pair: tuple[str | None, R]) -> tuple[tuple[int, float, str], ...]:
        return _sort_key(pair[1], self.order)


def _sort_key(row: Model, names: tuple[str, ...]) -> tuple[tuple[int, float, str], ...]:
    """``row``'s values of ``names``, numbers before text and each kind in its own order."""
    values = [field_value(row, name) for name in names]
    return tuple((0, float(one), "") if isinstance(one, int | float) else (1, 0.0, str(one)) for one in values)


def stacked_repositories() -> tuple[type[AnyStacked], ...]:
    """Every stacked repository, in the registry's order."""
    from idleonwikibot.repos._core.registry import all_repositories

    return tuple(repo for repo in all_repositories() if issubclass(repo, AnyStacked))
