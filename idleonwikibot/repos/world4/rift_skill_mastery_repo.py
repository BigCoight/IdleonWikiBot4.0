"""Skill Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.models.world4.rift_skill_mastery import RiftSkillMastery
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the Rift's mastery under.
FACT = "skill_mastery"


class RiftSkillMasteryRepo(Repository[RiftSkillMastery]):
    """`_customblocks.skill_mastery`, keyed ``skill:line``.

    One row per skill the Rift's screen can select and per line, as the
    extract stage ran the Rift's drawing for it.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for row in found["skills"]:
            try:
                mastery = RiftSkillMastery.model_validate(
                    {
                        "skill": row["skill"],
                        "skill_word": row["word"],
                        "line": row["line"],
                        "level_required": row["level"],
                        "bonus": row["text"],
                    }
                )
            except ValueError as error:
                self.version.problem(f"{FACT} {row.get('skill')}:{row.get('line')}: {error}")
                continue
            self.add(f"{mastery.skill}:{mastery.line}", mastery)
