"""One line of a skill's Mastery in the Rift."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText


class RiftSkillMastery(Model, WordsInBonus):
    """What a skill's Mastery grants at one total level.

    Read off the Rift's own lists and drawing by the extract stage
    (``facts.world_4.rift.skill_mastery.skill_mastery``): :attr:`bonus` is the text the Rift draws
    for that skill and line, with the skill's word, its line-1 replacement and
    its card line already applied as the drawing applies them.
    """

    #: The skill's position on the Rift's grid, from 0.
    skill: Count
    #: The word the game writes for the skill, or `None` where its list has
    #: only its padding (its newest skills, whose lines are their own).
    skill_word: DisplayText | None
    #: The skill's name in the game's skill list (``SkillNames``), by its number.
    skill_name: DisplayText
    #: The line, from 0.
    line: Count
    #: The skill's total level at which the line is granted.
    level_required: Count
    bonus: DisplayText

    class Meta:
        match_on = "line"

    def render(self) -> str:
        return f"{self.skill_word} {self.level_required}: {self.bonus}"

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The mastery by its skill and the level it needs."""
        return BonusFace(name=f"{self.skill_word or ''} {self.level_required}".strip(), text=text)
