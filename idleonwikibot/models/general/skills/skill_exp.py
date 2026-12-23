"""Which skills' EXP a Skill EXP multiplier reaches."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class SkillExpGrant(Model):
    """One ``giveEXP(skill, exp)`` of the game's code: the skill's number, 1 the first, and the EXP's code."""

    skill: int
    exp: str


class HeldGrant(Model):
    """A grant multiplying its EXP by a rule's answer only up to ``most``."""

    skill: int
    given: str
    most: float
    rule: str


class SkillExpGrants(Model):
    """The ``skill_exp_grants`` record."""

    grants: list[SkillExpGrant]
    held: list[HeldGrant]


class SkillExpMultiplier(Model):
    """A bonus multiplying Skill EXP: the skills whose EXP it raises, and the ones it leaves as they are."""

    class Meta:
        #: The bonus's key in its own repository.
        hide = ("row",)

    #: The bonus's row: its repository and its key there.
    repository: str
    row: str
    name: str
    text: DisplayText
    reached: list[str]
    missed: list[str]
    #: The missed skills whose shown multiplier holds the bonus while the EXP granted does not.
    shown_only: list[str] = []

    @property
    def unsaid(self) -> list[str]:
        """The missed skills the bonus's text does not name."""
        return [one for one in self.missed if one not in str(self.text)]

    def render(self) -> str:
        return f"{self.name}: not {', '.join(self.missed)}"
