"""Every repository at Skills and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.general.skills.skill import Skill as Skill
from idleonwikibot.models.general.skills.skill_exp import (
    SkillExpMultiplier as SkillExpMultiplier,
)
from idleonwikibot.models.general.skills.skill_icons import SkillIcons as SkillIcons
from idleonwikibot.models.general.skills.skilling_node import SkillingNode as SkillingNode
from idleonwikibot.repos.general.skills.skill_exp_multiplier_repo import (
    SkillExpMultiplierRepo as SkillExpMultiplierRepo,
)
from idleonwikibot.repos.general.skills.skill_icons_facts import (
    SkillIconsFacts as SkillIconsFacts,
)
from idleonwikibot.repos.general.skills.skill_repo import SkillRepo as SkillRepo
from idleonwikibot.repos.general.skills.skilling_node_repo import (
    SkillingNodeRepo as SkillingNodeRepo,
)
