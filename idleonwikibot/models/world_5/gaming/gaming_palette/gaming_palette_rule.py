"""How a Palette colour's bonus and chances follow its level."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class GamingPaletteRule(Model):
    """The constants of ``PaletteBonus``, ``LVupChance`` and ``PalUnlockChance``.

    A decay colour gives ``L / (L + decay_half)`` times its value, another
    ``L`` times it. Levelling up is ``luck / (base * max(scale_least, scale -
    scale_less) ** L)``, ``base`` and ``scale`` the colour's own columns; the
    unlock chance is ``luck / unlock``. See :mod:`facts.world_5.gaming.gaming_palette.palette_rules`.
    """

    decay_half: float
    scale_less: float
    scale_least: float

    def render(self) -> str:
        return f"Palette rules: decay half {self.decay_half:g}"
