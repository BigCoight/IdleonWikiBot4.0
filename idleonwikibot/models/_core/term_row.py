"""How a row answers a stat formula's term: the keys the term finds it by and its words for the effect read.

A term (``Holes("CosmoBonusQTY", 10, 0)``) finds rows by a key; a row found by its place in its
repository or by its key needs nothing of its own. A row found by a field of its own says which
(`KeyedTerm`), and a row whose words a term reads says which (`WordedTerm`): the row's model answers
for its row, never a field name written in a file.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol, runtime_checkable

#: A key a term compares with a row's: the game's number or text, as the row holds it.
type TermKey = str | int | float


@runtime_checkable
class KeyedTerm(Protocol):
    """A row a term finds by keys of its own, each with the effect of the row it names (None: the row's one)."""

    def term_keys(self) -> list[tuple[TermKey, int | None]]: ...


@dataclass(frozen=True, slots=True)
class TermRead:
    """What one reading of a row gives a term: the keys it is found by, each with the effect it names, and
    the words of each effect (picked by `at_slot`)."""

    keys: list[tuple[TermKey, int | None]]
    words: list[str]


@runtime_checkable
class ReadTerm(Protocol):
    """A row terms read in several ways: a reading, one of its model's own (a `StrEnum` it declares; any
    other refused), gives the row's keys and words, or None where that reading does not count the row."""

    def term_read(self, reading: str) -> TermRead | None: ...


@runtime_checkable
class WordedTerm(Protocol):
    """A row with the game's words for the effect a term reads of it (``slot``: which, where it holds several)."""

    def term_text(self, slot: int | None) -> str: ...


def words_of(row: object, slot: int | None = None) -> str:
    """``row``'s words for one of its effects where its model gives them (`WordedTerm`), else ""."""
    return row.term_text(slot) if isinstance(row, WordedTerm) else ""


# The common reads, one each: a model inherits the one naming its own field.


@runtime_checkable
class LabelledRow(Protocol):
    """A row whose own words tell it from another bonus of its name (a bubble's cauldron)."""

    def row_label(self) -> str: ...


def label_of(row: object) -> str:
    """``row``'s own words where its model gives them (`LabelledRow`), else ""."""
    return row.row_label() if isinstance(row, LabelledRow) else ""


class _HasIndex(Protocol):
    """A row holding ``index``."""

    @property
    def index(self) -> int: ...


class KeyedByIndex:
    """A row a term finds by its ``index``."""

    def term_keys(self: _HasIndex) -> list[tuple[TermKey, int | None]]:
        return [(self.index, None)]


class _HasBonus(Protocol):
    """A row holding ``bonus``."""

    @property
    def bonus(self) -> object: ...


class WordsInBonus:
    """A row whose words a term reads are its ``bonus``."""

    def term_text(self: _HasBonus, slot: int | None) -> str:
        return str(self.bonus)


class _HasDesc(Protocol):
    """A row holding ``desc``."""

    @property
    def desc(self) -> object: ...


class WordsInDesc:
    """A row whose words a term reads are its ``desc``."""

    def term_text(self: _HasDesc, slot: int | None) -> str:
        return str(self.desc)


class _HasDescription(Protocol):
    """A row holding ``description``."""

    @property
    def description(self) -> object: ...


class WordsInDescription:
    """A row whose words a term reads are its ``description``."""

    def term_text(self: _HasDescription, slot: int | None) -> str:
        return str(self.description)


class _HasText(Protocol):
    """A row holding ``text``."""

    @property
    def text(self) -> object: ...


class WordsInText:
    """A row whose words a term reads are its ``text``."""

    def term_text(self: _HasText, slot: int | None) -> str:
        return str(self.text)


class _HasEffect(Protocol):
    """A row holding ``effect``."""

    @property
    def effect(self) -> object: ...


class WordsInEffect:
    """A row whose words a term reads are its ``effect``."""

    def term_text(self: _HasEffect, slot: int | None) -> str:
        return str(self.effect)


class _HasPosition(Protocol):
    """A row holding ``position``."""

    @property
    def position(self) -> int: ...


class KeyedByPosition:
    """A row a term finds by its ``position``."""

    def term_keys(self: _HasPosition) -> list[tuple[TermKey, int | None]]:
        return [(self.position, None)]



class _HasId(Protocol):
    """A row holding ``id``."""

    @property
    def id(self) -> int: ...


class KeyedById:
    """A row a term finds by its ``id``."""

    def term_keys(self: _HasId) -> list[tuple[TermKey, int | None]]:
        return [(self.id, None)]

def at_slot(words: Sequence[object], slot: int | None) -> str:
    """The words of the effect ``slot`` names among a row's several; the first where it names none of them."""
    if slot is not None and 0 <= slot < len(words):
        return str(words[slot])
    return str(words[0]) if words else ""



def read_of(model: object, reading: str) -> TermRead | None:
    """``model``'s row as ``reading`` reads it; None where no reading is named, or it does not count the row.

    Raises:
        ValueError: For a reading named of a row that has none (a term names a reading its repository's model does not
            declare).
    """
    if not reading:
        return None
    if not isinstance(model, ReadTerm):
        raise ValueError(f"bonus_terms: reading {reading!r} named of {type(model).__name__}, which has no readings")
    return model.term_read(reading)
