"""When an NPC is shown."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class NpcAppearance(Model):
    """NPC ``npc`` (internal name) is shown from the first character's class level ``first_level``, from
    the highest character level ``highest_level``, or to ``classes`` only; it talks from class level
    ``talk_level``."""

    npc: str
    first_level: Count | None = None
    highest_level: Count | None = None
    classes: list[str] = []
    talk_level: Count | None = None

    def render(self) -> str:
        return f"{self.npc}: {self.model_dump(exclude_none=True)}"
