"""The cases brought to the Justice monument: who brings each, what its verdicts do, and how the picker treats
it (``justice_rules``); and the changes no one case makes."""

from __future__ import annotations

from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.world_5.the_caverns.monuments.justice_case import (
    JusticeCase,
    JusticeSpeaker,
)
from idleonwikibot.models.world_5.the_caverns.monuments.justice_rule import (
    JusticeAppearance,
    JusticeChange,
    JusticeLooseChange,
    JusticeTest,
    JusticeVerdict,
)
from idleonwikibot.repos._core.across import Across, Split
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_5.the_caverns.monuments.justice_rule_facts import (
    ONLY,
    JusticeRuleFacts,
)


class JusticeCasesRow(JusticeCase):
    """A case with its speaker's name and how the picker treats it."""

    npc: DisplayText | None = None
    appears: list[JusticeAppearance] | None = None
    redrawn: list[list[JusticeTest]] | None = None
    changes: list[JusticeChange] | None = None


class JusticeCaseRepo(Repository[JusticeCase]):
    """``HolesInfo``'s ``JusticeCases``, six ``|``-separated fields each, keyed by the case's position."""

    cases = Split(JusticeCase, "HolesInfo", "JusticeCases", "|", position="index")
    place = Place("The Caverns", "Monuments")


class JusticeSpeakerRepo(Repository[JusticeSpeaker]):
    """``HolesInfo``'s ``Justice_EnemyName``, keyed by the speaker's position."""

    speakers = Across(JusticeSpeaker, "HolesInfo", position="index", name="Justice_EnemyName")
    place = Place("The Caverns", "Monuments")


class JusticeVerdictRepo(Repository[JusticeVerdict]):
    """How the picker treats each case, keyed as `JusticeCaseRepo`'s cases."""

    place = Place("The Caverns", "Monuments")

    cases: JusticeCaseRepo
    justice: JusticeRuleFacts

    def build(self) -> None:
        rules = self.justice.get(ONLY)
        if rules is None:
            return
        for key, one in self.cases.items():
            self.add(key, rules.verdict(one.index))


class JusticeCases(Combined[JusticeCasesRow]):
    """`JusticeCaseRepo`'s cases with their speaker's name and how the picker treats them."""

    primary = JusticeCaseRepo
    joins = (
        Join(JusticeSpeakerRepo, on="npc_index", to="position", rename={"name": "npc"}, drop=("index",)),
        Join(JusticeVerdictRepo, drop=("index",)),
    )


class JusticeLooseChangeRepo(Repository[JusticeLooseChange]):
    """The Justice changes no one case makes, numbered from 1, keyed by that number."""

    place = Place("The Caverns", "Monuments", plumbing=True)
    row_key = "at"

    justice: JusticeRuleFacts

    def build(self) -> None:
        rules = self.justice.get(ONLY)
        if rules is not None:
            for one in rules.loose():
                self.add(str(one.at), one)
