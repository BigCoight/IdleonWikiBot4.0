"""Two talents whose effect picks by a rule of its own code: which skill, which god.

- **Crystal Countdown** lowers the EXP a random skill needs: ``KMexpreq = randomInt(1, 9)``, a skill
  by its place in ``Lv0`` (0 is the class level, so skill n is ``SkillNames[n - 1]``).
- **Polytheism** links a second god, the one at the talent level's last digit:
  ``GodsInfo[SkillLevels[505] - 10 * floor(SkillLevels[505] / 10)]``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

SKILL = Pieces(
    anchor=Name("KMexpreq"),
    pieces=("DNSM.h.KMexpreq = random.randomInt($first_skill, $last_skill)",
            "1 - GetTalentNumber(1, $skill_talent) / 100"),
    holes={"first_skill": Int(), "last_skill": Int(), "skill_talent": Int()},
)
GOD = Pieces(
    anchor=Literal("God_Not_Unlocked"),
    pieces=(Same("SkillLevels[$god_talent] - $digits * floor(SkillLevels[$god_talent] / $digits)"),),
    holes={"god_talent": Int(), "digits": Int()},
)


class TalentPicksRecord(Model):
    """The ``talent_picks`` record."""

    #: Crystal Countdown's talent, and its skill, drawn from these places in ``Lv0``.
    skill_talent: int
    first_skill: int
    last_skill: int
    #: Polytheism's talent, and the god it links: its level modulo ``digits``.
    god_talent: int
    digits: int


TALENT_PICKS = Fact(
    name="talent_picks",
    at=WHOLE_FILE,
    about="which skill Crystal Countdown picks and which god Polytheism links",
    read=Join({"skill": SKILL, "god": GOD}, flat=True),
    gives=TalentPicksRecord,
    place=Place("Talents"),
)
