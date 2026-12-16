"""What the game's code does with a palette colour's bonus."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class PaletteEffect(Model):
    """Whether any read of the code names the colour."""

    read: bool

    class Meta:
        hide = ("read",)
