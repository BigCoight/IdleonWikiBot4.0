"""The task Masterius's Inner Voice sets a class."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class MasterClassTask(Model):
    """What the Inner Voice says a class must do for its Master Class.

    ``class_id`` is `None` for the line every class without a Master Class hears.
    """

    class_id: Count | None = None
    line: DisplayText

    def render(self) -> str:
        return f"{self.class_id}: {self.line}"

    class Meta:
        hide = ("class_id",)
