"""The sprites a vial is drawn between: the game draws them per vial level; a list shows level 1's."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class BonusVial(Model):
    """The bottle's sprite and the overlay's, as internal asset paths."""

    bottle_sprite: str
    overlay_sprite: str
