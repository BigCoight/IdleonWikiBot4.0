"""Skill Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.facts.world_4.rift.skill_mastery.skill_mastery import SKILL_MASTERY
from idleonwikibot.models.world_4.rift.skill_mastery.rift_skill_mastery import (
    RiftSkillMastery,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class RiftSkillMasteryFacts(Repository[RiftSkillMastery]):
    """`_customblocks.skill_mastery`, keyed ``skill:line``.

    One row per skill the Rift's screen can select and per line, as the
    extract stage ran the Rift's drawing for it.
    """
    place = Place("Rift", "Skill Mastery")

    def build(self) -> None:
        found = self.fact(SKILL_MASTERY)
        if found is None:
            return
        for row in found.skills:
            try:
                mastery = RiftSkillMastery.model_validate(
                    {
                        "skill": row.skill,
                        "skill_word": row.word,
                        "line": row.line,
                        "level_required": row.level,
                        "bonus": row.text,
                    }
                )
            except ValueError as error:
                self.version.problem(f"{SKILL_MASTERY.name} {row.skill}:{row.line}: {error}")
                continue
            self.add(f"{mastery.skill}:{mastery.line}", mastery)
