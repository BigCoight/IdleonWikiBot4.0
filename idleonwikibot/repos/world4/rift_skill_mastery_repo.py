"""Skill Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.facts.world4.skill_mastery import SKILL_MASTERY
from idleonwikibot.models.world4.rift_skill_mastery import RiftSkillMastery
from idleonwikibot.repos.base import Repository

#: The record the facts pass writes the Rift's mastery under.
FACT = "skill_mastery"


class RiftSkillMasteryRepo(Repository[RiftSkillMastery]):
    """`_customblocks.skill_mastery`, keyed ``skill:line``.

    One row per skill the Rift's screen can select and per line, as the
    extract stage ran the Rift's drawing for it.
    """
    category = "Worlds/4"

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
                self.version.problem(f"{FACT} {row.skill}:{row.line}: {error}")
                continue
            self.add(f"{mastery.skill}:{mastery.line}", mastery)
