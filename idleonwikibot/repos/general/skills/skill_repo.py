"""The skills."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_of
from idleonwikibot.models.general.skills.skill import Skill
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section, Value
from idleonwikibot.repos._core.places import Place

#: The game's blank, used for a statistic slot a skill does not fill.
BLANK = "_"


class SkillRepo(Repository[Skill]):
    """`SkillNames` and `SkillDescriptions`, keyed by the skill's name.

    Joined by position. The game keeps four spare slots at the end whose names
    are the numbers `21` to `24`; they are kept in the ordered view, where the
    position is what the game indexes, and out of the keyed one.

    **This is where `ExpType`'s names come from.** That enum is hand-written and
    stops at ten skills; the game ships twenty. The two are
    checked against each other in the tests rather than one being derived from
    the other, because the enum is offset by one -- the game's skill 0 is
    Mining, and `ExpType` reserves 0 for the class level, which is not a skill.
    """

    skill_names = Value(Texts, "SkillNames")
    descriptions = Section(Texts, "SkillDescriptions")
    columns_from = "SkillNames"
    place = Place("Skills", plumbing=True)

    def build(self) -> None:
        names = self.skill_names.values
        panels = values_of(self.descriptions)

        if len(panels) != len(names):
            self.version.problem(
                f"SkillNames holds {len(names)} skill(s) and SkillDescriptions "
                f"{len(panels)} panel(s); they are joined by position"
            )

        for index, name in enumerate(names):
            labels = panels[index] if index < len(panels) else []
            skill = Skill(
                index=index,
                name=name,
                statistics=[str(one) for one in labels if str(one) != BLANK],
            )
            self.add(str(skill.name), skill)

    def is_placeholder(self, key: str, value: Skill) -> bool:
        """The four spare slots, whose names are the numbers 21 to 24."""
        return key.isdigit()
