"""Skill Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.facts.world_4.rift.skill_mastery.skill_mastery import SKILL_MASTERY
from idleonwikibot.models._core.plain_values import whole_of
from idleonwikibot.models.world_4.rift.skill_mastery.rift_skill_mastery import (
    RiftSkillMastery,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.general.skills.skill_repo import SkillRepo


class RiftSkillMasteryFacts(Repository[RiftSkillMastery]):
    """`_customblocks.skill_mastery`, keyed ``skill:line``.

    One row per skill the Rift's screen can select and per line, as the
    extract stage ran the Rift's drawing for it. Each line carries its skill's
    name from the game's skill list, by the skill's number.
    """

    place = Place("Rift", "Skill Mastery")
    skills: SkillRepo

    def build(self) -> None:
        found = self.fact(SKILL_MASTERY)
        if found is None:
            return
        names = [str(one.name) for one in self.skills.as_list]
        for row in found.skills:
            if not 0 <= row.skill < len(names):
                self.version.problem(
                    f"{SKILL_MASTERY.name} {row.skill}:{row.line}: SkillNames holds {len(names)}"
                )
                continue
            try:
                mastery = RiftSkillMastery(
                    skill=row.skill,
                    skill_word=row.word,
                    skill_name=names[row.skill],
                    line=row.line,
                    level_required=whole_of(row.level),
                    bonus=row.text,
                )
            except ValueError as error:
                self.version.problem(
                    f"{SKILL_MASTERY.name} {row.skill}:{row.line}: {error}"
                )
                continue
            self.add(f"{mastery.skill}:{mastery.line}", mastery)
