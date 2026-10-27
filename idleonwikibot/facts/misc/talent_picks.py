"""Two talents whose effect picks by a rule of its own code: which skill, which god.

- **Crystal Countdown** lowers the EXP a random skill needs: ``KMexpreq = randomInt(1, 9)``, a skill
  by its place in ``Lv0`` (0 is the class level, so skill n is ``SkillNames[n - 1]``).
- **Polytheism** links a second god, the one at the talent level's last digit:
  ``GodsInfo[SkillLevels[505] - 10 * floor(SkillLevels[505] / 10)]``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal, Name
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model

SKILL = Pieces(
    anchor=Name("KMexpreq"),
    pieces=("DNSM.h.KMexpreq = random.randomInt($first_skill, $last_skill)",
            "1 - GetTalentNumber(1, $skill_talent) / 100"),
    holes={"first_skill": Int(0, 30), "last_skill": Int(0, 30), "skill_talent": Int(0, 999)},
)
GOD = Pieces(
    anchor=Literal("God_Not_Unlocked"),
    pieces=(Same("SkillLevels[$god_talent] - $digits * floor(SkillLevels[$god_talent] / $digits)"),),
    holes={"god_talent": Int(0, 999), "digits": Int(2, 100)},
)


def read_talent_picks(root: Any, source: bytes) -> Record:
    """The two rules, one record."""
    return {**SKILL(root, source), **GOD(root, source)}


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
    read=read_talent_picks,
    gives=TalentPicksRecord,
)
