"""Where the game grants a skill's EXP by the skill's number, and the rule one grant holds down.

``giveEXP(9, WorshipStuff("ExpRewards", 0))`` grants Worship its rule's answer. Sailing's grant multiplies by
its rule only up to a bound: ``giveEXP(13, CaptainEXPgain * min(1, Sailing("SailingExpMulti", 0, 0)))``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Raw, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.sites import CallSites
from idleonwikibot.models.general.skills.skill_exp import SkillExpGrants
from idleonwikibot.repos._core.places import Place

SKILL_EXP_GRANTS = Fact(
    name="skill_exp_grants",
    at=WHOLE_FILE,
    about="each grant of a skill's EXP by the skill's number, and each rule a grant multiplies by only up to a bound",
    read=Join({
        "grants": CallSites("_customBlock_giveEXP", ("skill", "exp"), {"skill": Int(low=1), "exp": Raw()}, least=1),
        "held": Collect(
            "giveEXP($skill, $given * min($most, Sailing($rule, 0, 0)))",
            holes={"skill": Int(low=1), "given": Code(), "most": Number(), "rule": Text()},
            anchor=Name("_customBlock_giveEXP"),
        ),
    }),
    gives=SkillExpGrants,
    place=Place("Skills"),
)
