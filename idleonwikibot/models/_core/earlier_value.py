"""A field's value before a build changed it (``repos/_core/field_history.py`` reads them)."""

from __future__ import annotations

from typing import Self

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.exported_data import ExportedRow
from idleonwikibot.models._core.types import DisplayText

#: A stored field's value, typed as its model declares it: the game's text arrives as a GameText.
StoredValue = DisplayText | float | bool | None


class EarlierValue(Model):
    """A row's field as it stood before a build changed it, and what that build made it."""

    #: The changed row's key in its repository.
    key: str
    #: The build that changed it.
    build: str
    before: StoredValue
    after: StoredValue

    class Meta:
        # The changed row's key: which row a change is of, read by its history's key.
        hide = ("key",)

    @classmethod
    def changed(cls, key: str, build: str, before: object, after: object) -> Self:
        """A stored change's field, its two values typed as a stored value."""
        values: dict[str, object] = {"key": key, "build": build, "before": before, "after": after}
        return cls.model_validate(values)

    @classmethod
    def exported(cls, rows: dict[str, ExportedRow]) -> list[Self]:
        """The rows a build's exported history holds, read back."""
        return [cls.model_validate(row) for row in rows.values()]
