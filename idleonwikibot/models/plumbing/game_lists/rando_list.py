"""One entry of the game's positional list-of-lists."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class RandoList(Model):
    """A single list from ``RANDOlist``.

    The section is a bare array of arrays. The game indexes into it by position
    and nothing in the bundle says what any entry means, so ``name`` comes from
    ``overrides/tables/randolist.toml`` and is empty for entries nobody has identified.
    """

    index: int
    name: str = ""
    elements: list[str]

    class Meta:
        match_on = "name"
        hide = ("index",)

    @property
    def is_named(self) -> bool:
        return bool(self.name)

    def render(self) -> str:
        label = self.name or f"#{self.index}"
        return f"{label} ({len(self.elements)})"
