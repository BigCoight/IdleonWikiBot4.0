"""A field's value before a build changed it (``repos/_core/earlier_values.py`` reads them)."""

from __future__ import annotations

from pydantic import JsonValue

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class EarlierValue(Model):
    """A field's value before a build changed it, shown through the rotation before that build's first."""

    through: Count
    before: JsonValue
    after: JsonValue

    def render(self) -> str:
        return f"through {self.through}: {self.before!r} -> {self.after!r}"
