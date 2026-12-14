"""The Royal Armory upgrade that lets Royal Guardian talents be made super.

``RunCodeOfTypeXforThingY("IsRGsuperAllowed")`` is::

    1 <= RoyalG("ArmoryUpgBonus", upgrade, 0) ? 1 : 0

``upgrade`` is the upgrade's place in ``ArmoryUpg`` and ``level`` the bonus it must reach.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.talents.super_talent_unlock import SuperTalentUnlockRead
from idleonwikibot.repos._core.places import Place

SUPER_TALENT_UNLOCK = Fact(
    name="super_talent_unlock",
    at=WHOLE_FILE,
    about="the Royal Armory upgrade, and the bonus it must reach, before Royal Guardian talents can be made super",
    read=Pieces(
        ('if ($_ == "IsRGsuperAllowed") { return RoyalG("ArmoryUpgBonus", $upgrade, 0) >= $level ? 1 : 0 }',),
        holes={"upgrade": Int(), "level": Int()},
        anchor=Literal("IsRGsuperAllowed"),
    ),
    gives=SuperTalentUnlockRead,
    place=Place("Talents"),
)
