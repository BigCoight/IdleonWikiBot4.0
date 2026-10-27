"""Which picture the game draws as a skill's icon::

    this._ClassIcon = addImgInst("ClassIcons" + (ExpType + 41) + ".png")

``ExpType`` is the skill's experience type: 0 is combat, Mining 1, Smithing 2.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.general.skills.skill_icons import SkillIcons
from idleonwikibot.repos._core.places import Place

SKILL_ICONS = Fact(
    name="skill_icons",
    at=WHOLE_FILE,
    about="which picture the game draws as a skill's icon",
    read=Pieces(
        anchor=Literal("ClassIcons"),
        pieces=('this._ClassIcon = addImgInst("ClassIcons" + (ExpType + $offset) + ".png")',),
        holes={"offset": Int(0, 1000)},
    ),
    gives=SkillIcons,
    publish=OneRow("skill_icons", place=Place("Skills")),
)
