"""An obstruction of the Jelly operation, and the bonus clearing it gives."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count, DisplayText, Numeric


class JellyObstruction(Model):
    """An obstruction of the Jelly operation, and the bonus clearing it gives.

    Read from entries 45, 46, 47 of the ragged ``Research`` list, in step.
    """

    #: The position within each entry, from 0.
    index: Count
    #: The obstruction's name.
    name: DisplayText
    #: The bonus clearing it gives; `{` is `bonus`.
    description: DisplayText
    #: What fills the description's `{`.
    bonus: Numeric

    class Meta:
        match_on = "index"
        title = "name"

    def render(self) -> str:
        return str(self.name)
