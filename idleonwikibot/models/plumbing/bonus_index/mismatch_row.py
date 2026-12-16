"""A row whose text and effect disagree, as a row carries it: :class:`core.bonuses.text_effect.Mismatch`'s fields."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class MismatchRow(Model):
    """One row whose text and effect disagree: its kind, the row (``repository``, ``key``, ``name``, ``text``), the
    stats that read it, and what the kind says of it (``reaches``, ``values``)."""

    kind: str
    repository: str
    key: str
    name: str
    text: str
    stats: tuple[str, ...]
    reaches: tuple[str, ...] = ()
    values: tuple[float, ...] = ()

    class Meta:
        hide = ("key",)

    @classmethod
    def of(cls, found: object) -> MismatchRow:
        """A mismatch's fields, read by name."""
        return cls.model_validate(found, from_attributes=True)
