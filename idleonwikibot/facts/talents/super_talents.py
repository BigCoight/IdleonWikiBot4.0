"""Which talents can be made super, and how many super talents a character has.

The talent screen's "Make Super" button refuses a talent where either test holds::

    1 == RunCodeOfTypeXforThingY("TalentBannedforAllLV", talent)
    || first <= this._SkillIconSelected && last >= this._SkillIconSelected
       && 0 == RunCodeOfTypeXforThingY("IsRGsuperAllowed", "a")

- ``banned``: the talents no super can be put on, by the talent's number.
- ``guardian``: the talents that can be made super only once ``IsRGsuperAllowed``
  holds, with the talent bound as ``this._SkillIconSelected``.
- ``guardian_allowed``: that unlock, a Royal Armory upgrade's bonus (``super_talent_unlock`` reads which).
- ``slots``: the super talents one character can hold, ``SuperTalentPTS_totaltospend``.
- ``levels``: the levels a super talent adds, ``SuperTalentPTS_LVgiven``.
- ``unlocked``: whether the super talent button shows, ``SuperTalentPTS_unlockedstatus``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts._core.rules import Rules
from idleonwikibot.facts.shapes.rules import BranchRule, ExpressionRule, RuleSet
from idleonwikibot.repos._core.places import Place

#: The dispatch holding the talent tests.
TESTS = "RunCodeOfTypeXforThingY"
#: The dispatch holding the super talent counts.
COUNTS = "Thingies"


SUPER_TALENTS = Fact(
    name="super_talents",
    at=WHOLE_FILE,
    about="which talents can be made super, the unlock some need, and the super talents a character holds",
    read=RuleSet(
        {
            "banned": BranchRule(TESTS, "TalentBannedforAllLV"),
            "guardian": ExpressionRule(
                "the talents that need the super unlock",
                ((str.isdigit, "<=", "this", ".", "_SkillIconSelected"), ("IsRGsuperAllowed",)),
                kind="binary_expression",
            ),
            "guardian_allowed": BranchRule(TESTS, "IsRGsuperAllowed"),
            "slots": BranchRule(COUNTS, "SuperTalentPTS_totaltospend"),
            "levels": BranchRule(COUNTS, "SuperTalentPTS_LVgiven"),
            "unlocked": BranchRule(COUNTS, "SuperTalentPTS_unlockedstatus"),
        },
    ),
    gives=Rules,
    place=Place("Talents"),
)
