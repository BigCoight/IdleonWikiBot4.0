"""A code fact's map of lists, or of single entries, read as rows: ``FactGroups``, ``FactEntries``.

A fact record that holds rows by group (a bucket's draws by tier) is read as a declared section is,
never picked apart in a build: each row is the group's entry read into the declaration's model with
the group's key under ``group``. The default build adds them under the repository's ``row_key``; a
build whose record holds no such map (read before the game had it) holds none.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable, Mapping, Sequence
from typing import Protocol, Self, overload, runtime_checkable

from pydantic import BaseModel, ValidationError

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.group import tagged_row
from idleonwikibot.repos._core.declared_sections import Reads, declare_rows


@runtime_checkable
class ReadsFacts(Protocol):
    """What reads a fact's rows: a repository, which reads its build's facts."""

    def fact[F: BaseModel](self, fact: Fact[F]) -> F | None: ...


class _FactRows(ABC):
    """What every declared read of a fact holds: the fact, named in a problem, and its place in its
    repository's declared sections."""

    def __init__(self, named: str) -> None:
        self.named = named

    def __set_name__(self, owner: type, attribute: str) -> None:
        declare_rows(owner, self)

    @property
    def where(self) -> str:
        """The fact, as a problem names it."""
        return self.named

    @abstractmethod
    def rows_for(self, reads: Reads) -> Mapping[str, Model]:
        """The rows the declaration reads of the repository's build."""


class FactGroups[R: BaseModel, E: Model, M: Model](_FactRows):
    """The groups ``groups`` reads of ``fact``'s record (a map of lists of ``E``), as ``model`` rows tagged
    with their key under ``group``.

    Reads:
        A code fact's record holding a map of lists (``arcade_grants``: each bucket's draws by tier).
    Gives:
        One ``model`` row per list entry, tagged with its list's key under ``group``, keyed by position.
    Use when:
        A repository reads rows a code fact holds in groups.
    Not when:
        The rows sit in a raw section (`Section` with ``grouped=True``) or the fact holds a map of single entries
        (`FactEntries`).
    Example:
        ``code = FactGroups(ARCADE_GRANTS, bucket_draws, ArcadeCodeDraw, group="tier")`` (`ArcadeCodeDrawRepo`).
    """

    def __init__(self, fact: Fact[R], groups: Callable[[R], Mapping[str, Sequence[E]] | None], model: type[M],
                 group: str) -> None:
        super().__init__(fact.name)
        self.fact = fact
        self.groups = groups
        self.model = model
        self.group = group


    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...
    @overload
    def __get__(self, instance: Reads, owner: type) -> Mapping[str, M]: ...
    def __get__(self, instance: Reads | None, owner: type) -> Self | Mapping[str, M]:
        """The rows, read by the repository that declares them, for a build of its own."""
        return self if instance is None else self.rows_for(instance)

    def rows_for(self, reads: Reads) -> Mapping[str, M]:
        """Every group's rows in order, each under ``<group>:<position in it>``."""
        record = reads.fact(self.fact) if isinstance(reads, ReadsFacts) else None
        held = None if record is None else self.groups(record)
        return {f"{key}:{at}": tagged_row(self.model, entry, self.group, key)
                for key, entries in (held or {}).items() for at, entry in enumerate(entries)}


class FactEntries[R: BaseModel, E: Model, M: Model](_FactRows):
    """The entries ``entries`` reads of ``fact``'s record (a map of ``E`` by key, a reward's grant by its id), as
    ``model`` rows with the key under ``key``; an entry that does not fit is reported and left out.

    Reads:
        A code fact's record holding a map of entries by key (``arcade_grants``: each reward's grant by its id).
    Gives:
        One ``model`` row per entry, its key under ``key``.
    Use when:
        A repository reads one-per-key rows a code fact holds.
    Not when:
        The fact holds lists (`FactGroups`), or the rows are a raw section's (`Section` with ``keyed=True``).
    Example:
        ``grants = FactEntries(ARCADE_GRANTS, grants_of, ArcadeGrant, key="id")`` (`ArcadeGrantFacts`).
    """

    def __init__(self, fact: Fact[R], entries: Callable[[R], Mapping[str, E] | None], model: type[M], key: str) -> None:
        super().__init__(fact.name)
        self.fact = fact
        self.entries = entries
        self.model = model
        self.key = key


    def rows_for(self, reads: Reads) -> Mapping[str, M]:
        """Every entry in the record's order, under its key."""
        record = reads.fact(self.fact) if isinstance(reads, ReadsFacts) else None
        found: dict[str, M] = {}
        for key, entry in ((None if record is None else self.entries(record)) or {}).items():
            try:
                found[key] = tagged_row(self.model, entry, self.key, key)
            except ValidationError as error:
                reads.version.problem(f"{self.fact.name} {key}: {error}")
        return found
