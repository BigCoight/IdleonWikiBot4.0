"""One obol an obol stack can give."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class ObolStackObol(Model):
    """An obol of one stack, with the odds of one stack giving it.

    Using a stack draws `draws` obols, each from the stack's list; read through
    `ObolStackRepo`.
    """

    #: The stack used, by internal id (``GemP9``).
    stack: str
    #: The obol given, by internal id.
    item: str
    #: How many obols one stack draws.
    draws: Count
    #: The chance that one stack gives at least one of the obol.
    chance: Numeric

    def render(self) -> str:
        return f"{self.stack}: {self.item}"
