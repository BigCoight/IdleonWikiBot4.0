"""Which keys a list the game ships names, where the build may not ship the list at all."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Membership[K]:
    """The keys a list names; for every key unknown, not ``False``, where the build has no such list.

    A row joined from a list says ``True`` or ``False`` only where the list was read: a build that predates the
    list cannot say whether a monster draws a boss bar, and ``False`` would publish a guess.
    """

    named: frozenset[K] | None

    @classmethod
    def of(cls, keys: Iterable[K] | None) -> Membership[K]:
        """The keys of ``keys``; unknown where there is no list."""
        if keys is None:
            return cls(None)
        return cls(frozenset(keys))

    def holds(self, key: K) -> bool | None:
        """Whether the list names ``key``; none where there is no list."""
        if self.named is None:
            return None
        return key in self.named

    def lacks(self, key: K) -> bool | None:
        """Whether the list leaves ``key`` out; none where there is no list."""
        if self.named is None:
            return None
        return key not in self.named

    def value_of(self, key: K) -> bool | None:
        """:meth:`holds`, as a declared section joins it onto a row."""
        return self.holds(key)

    def lacking(self) -> Lacking[K]:
        """This list joined as whether it leaves each key out (``lacks``): a list of exceptions."""
        return Lacking(self)


@dataclass(frozen=True)
class Lacking[K]:
    """A :class:`Membership` joined onto a row as :meth:`Membership.lacks`: ``True`` where the list leaves it out."""

    members: Membership[K]

    def value_of(self, key: K) -> bool | None:
        """Whether the list leaves ``key`` out; none where there is no list."""
        return self.members.lacks(key)


@dataclass(frozen=True)
class Always:
    """One value joined onto every row (a value the game holds that no fact reads yet, given by the repository)."""

    value: int | float | str

    def value_of(self, key: str) -> int | float | str:
        """The value, whatever the row."""
        return self.value
