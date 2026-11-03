"""One row of a hand-kept override file, typed: what a person wrote, checked for its shape on load."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import ClassVar, Self

from pydantic import BaseModel, ConfigDict

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.field_reads import field_value


class OverrideRow(BaseModel):
    """A row of an override file. One shape per file; a file whose rows take two shapes declares
    two variants and loads their union. Loading checks the shape only and needs no build; a
    check against a build is an override claim (``core/wiki/override_claims.py``)."""

    model_config = ConfigDict(frozen=True, extra="forbid")


class MatchedRow(OverrideRow):
    """A row naming the rows it applies to by some of their fields: each of ``matched_on`` it gives
    must equal the row's field of that name; a field it leaves out matches any."""

    #: The fields an entry may give, the earlier winning a tie (:func:`most_specific`).
    matched_on: ClassVar[tuple[str, ...]] = ()

    def closeness(self, row: BaseModel) -> tuple[int, tuple[bool, ...]] | None:
        """How closely the entry names ``row``: how many fields it gives, then which; none where a field differs."""
        given = tuple(field_value(self, name) is not None for name in self.matched_on)
        if any(held and field_value(self, name) != field_value(row, name)
               for name, held in zip(self.matched_on, given, strict=True)):
            return None
        return sum(given), given


def most_specific[M: MatchedRow](entries: Sequence[M], row: BaseModel) -> M | None:
    """The entry naming ``row`` most closely: of those matching it, the one giving most fields (the
    earlier field winning a tie), the first written of equals."""
    best: tuple[tuple[int, tuple[bool, ...]], M] | None = None
    for entry in entries:
        close = entry.closeness(row)
        if close is not None and (best is None or close > best[0]):
            best = (close, entry)
    return best[1] if best is not None else None


class Evidence(OverrideRow):
    """A name the build holds in no field of its own, kept with the text that shows it: the
    item ``item`` must still say ``text`` in its ``field`` (a dotted path on the item)."""

    item: str
    field: str
    text: str


class OverrideFile(OverrideRow):
    """A whole override file: its tables as fields, each row an :class:`OverrideRow`. Each file under
    ``overrides/`` has one, in ``models/overrides/<folder>/<stem>.py``; read by ``override_file``."""

    #: The file's stem, as ``FOLDER_OF`` names it.
    stem: ClassVar[str]

    @classmethod
    def of(cls, document: Mapping[str, Json]) -> Self:
        """``document`` (the file as TOML reads it) as this file's model.

        Raises:
            pydantic.ValidationError: If a table or row does not fit.
        """
        return cls.model_validate(document)

