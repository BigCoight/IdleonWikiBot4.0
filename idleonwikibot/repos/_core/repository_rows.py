"""A repository's rows: added under a key or in order, named from the game's tables, and read back."""

from __future__ import annotations

import typing
from abc import ABC, abstractmethod
from collections.abc import Mapping, Sequence
from string import Formatter

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import field_value
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.never_shown import NeverShown
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.version import Version


class ReadRows(ABC):
    """A repository's rows read back as models of any kind: what a holder of any repository reads."""

    @abstractmethod
    def __len__(self) -> int: ...

    @abstractmethod
    def get(self, key: str) -> Model | None: ...

    @abstractmethod
    def require(self, key: str) -> Model: ...

    @abstractmethod
    def at(self, index: int) -> Model: ...

    @abstractmethod
    def contains(self, key: str) -> bool: ...

    @property
    @abstractmethod
    def by_key(self) -> Mapping[str, Model]: ...

    @property
    @abstractmethod
    def as_list(self) -> Sequence[Model]: ...

    @abstractmethod
    def items(self) -> Sequence[tuple[str, Model]]: ...


class _Rows[T: Model]:
    """Holds a repository's rows, by key and in order."""

    version: Version
    names_from: typing.ClassVar[NameSource | None]
    never_shown: typing.ClassVar[tuple[NeverShown, ...]]
    #: The field the default build keys the declared section's rows by, or a pattern over the row's fields
    #: and its ``position`` (``"{tier}:{id}"``, ``"Bonus {position}"``); their position or key where none.
    row_key: str | None = None
    _items: list[T]
    _by_key: dict[str, T]

    def __len__(self) -> int:
        return len(self._items)

    def add(self, key: str, value: T) -> None:
        """Record a model under a key, and in order.

        Placeholder rows -- ``FILLER``, ``UNDER CONSTRUCTION`` and friends -- are
        added to the ordered view only. The game indexes into these arrays, so
        dropping a placeholder outright would shift every later entry; but keying
        them serves nothing, and several rows sharing the name ``FILLER`` would
        collide with each other.
        """
        if self._never_shown(value):
            return
        self._resolve_name(key, value)
        # Both of the skip cases below still append: the ordered view has to hold
        # every row the game shipped, or indexes into it stop lining up.
        if self.is_placeholder(key, value):
            self._items.append(value)
            return
        if key in self._by_key:
            self.version.problem(
                f"{type(self).__name__}: duplicate key {key!r}; keeping the first "
                f"in the keyed view, both in the ordered one"
            )
            self._items.append(value)
            return
        self._by_key[key] = value
        self._items.append(value)

    def add_rows(self, rows: Mapping[int, T] | Mapping[str, T], key: str | None = None) -> None:
        """Record a declared section's rows, each under its field ``key`` or the pattern ``key`` makes of its
        fields and position, or under its position where none is named."""
        for index, row in rows.items():
            self.add(row_key(key, index, row), row)

    def append(self, value: T) -> None:
        """Record a model that has no meaningful key."""
        if self._never_shown(value):
            return
        self._items.append(value)

    def append_named(self, key: str, value: T) -> None:
        """Record an ordered-only model that still has an id worth naming.

        `MonsterMapRepo` is the case: an enemy appearing on a second map is a real
        row with a real monster id, but it must not take the key the first one
        holds. Without this it would be the same monster, named in the keyed
        export and unnamed in the ordered one.
        """
        if self._never_shown(value):
            return
        self._resolve_name(key, value)
        self._items.append(value)

    def _never_shown(self, value: T) -> bool:
        """Whether a declaration in :attr:`never_shown` leaves this row out."""
        return any(one.matches(value) for one in self.never_shown)

    def _resolve_name(self, key: str, value: T) -> None:
        """Fill in ``display_name`` from the game's own tables, if opted in.

        Done here rather than at each construction site so that one resolver
        serves every repository and no row can be missed by an edit that forgets
        it -- and done *before* the placeholder and duplicate branches in
        :meth:`add`, because those rows still reach the ordered export.

        Raises:
            TypeError: If a repository names a source but its model has nowhere
                to put the answer. Silently resolving into nothing would leave
                the export exactly as it was and report success.
        """
        if self.names_from is None:
            return
        if "display_name" not in type(value).model_fields:
            raise TypeError(
                f"{type(self).__name__} sets names_from={self.names_from.value!r}, "
                f"but {type(value).__name__} has no `display_name` field to hold "
                f"the resolved name."
            )
        # Imported here rather than at module scope: that repository is built
        # on this class. Reached through the loader, so a repository that put
        # itself in its own name source is caught as a cycle rather than
        # deadlocking -- which is how the one real cycle here was found.
        from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo

        resolver = Loader.for_version(self.version).get(DisplayNameRepo)
        value.display_name = resolver.resolved(self.names_from, key)  # type: ignore[attr-defined]

    def is_placeholder(self, key: str, value: T) -> bool:
        """Whether this entry is padding rather than content.

        Override where a repository's padding is not recognisable from its key.
        """
        return is_placeholder(key)

    def get(self, key: str) -> T | None:
        return self._by_key.get(key)

    def require(self, key: str) -> T:
        """Fetch by key, failing loudly if absent.

        Printing a warning and returning an empty string instead puts a missing
        item on the wiki as blank text.

        Raises:
            KeyError: If the key is absent, naming the repository and the version.
        """
        try:
            return self._by_key[key]
        except KeyError:
            raise KeyError(
                f"{type(self).__name__} has no entry {key!r} in version "
                f"{self.version.version}"
            ) from None

    def at(self, index: int) -> T:
        return self._items[index]

    def contains(self, key: str) -> bool:
        return key in self._by_key

    @property
    def by_key(self) -> dict[str, T]:
        """Keyed view, in insertion order."""
        return dict(self._by_key)

    @property
    def as_list(self) -> list[T]:
        """Ordered view. The TypeScript export uses this."""
        return list(self._items)

    def items(self) -> list[tuple[str, T]]:
        return list(self._by_key.items())


def row_key(key: str | None, position: int | str, row: Model) -> str:
    """A declared row's key: its position where ``key`` is None, its field ``key``, or the pattern ``key``
    filled with the row's fields and its ``position`` (``"{tier}:{id}"`` -> ``"3:a19"``)."""
    if key is None:
        return str(position)
    if "{" not in key:
        return str(field_value(row, key))
    names = {name for _, name, _, _ in Formatter().parse(key) if name}
    values: dict[str, object] = {name: position if name == "position" else field_value(row, name) for name in names}
    return key.format_map(values)
