"""How many frames one weapon's block holds on each attack animation's weapon sheet."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextsByKey, whole_of
from idleonwikibot.models.items.weapon_sheet import AttackFrames
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class AttackFramesRepo(Repository[AttackFrames]):
    """One row per attack animation, keyed by its name: ``TotalFramesPerSpriteForAnimationABC``."""

    blocks = Section(TextsByKey, "TotalFramesPerSpriteForAnimationABC", one=True)
    place = Place("Items", plumbing=True)

    def build(self) -> None:
        for key, frames in self.blocks.values.items():
            self.add(str(key), AttackFrames(animation=str(key), frames=whole_of(frames)))
