"""Study: each cavern Bolaia can study, with the bonus a study level gives there (``StudyBolaiaBonuses``)."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.cavern_rules import STUDY_RULES
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models.world_5.the_caverns.bolaia_study import BolaiaStudy
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.declared import PricedRepo
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.world_5.the_caverns.bolaia_studies.bolaia_study_repo import (
    BolaiaStudyRepo,
)

#: The rule's second argument where the game reads a study's bonus (``99`` asks whether it is studied).
BONUS = bot_parameter(0, why="StudyBolaiaBonuses' second argument where it returns the bonus; 99 asks whether the study is done instead")


class StudyRow(BolaiaStudy):
    """A Bolaia study with the bonus a study level gives."""

    bonus: RulePrice | None = None


class StudyBonusRepo(PricedRepo):
    """Each cavern's study bonus by its study level, its base and cap included."""

    place = Place("The Caverns", "Bolaia Studies")
    declared = Rule(STUDY_RULES, "StudyBolaiaBonuses", over=BolaiaStudyRepo, arguments=(BONUS,), mode=Mode.PRICED)


class Study(Combined[StudyRow]):
    """`BolaiaStudyRepo`'s caverns with their study bonus as ``bonus``."""

    primary = BolaiaStudyRepo
    joins = (Join(StudyBonusRepo, into="bonus"),)
