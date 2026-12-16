"""The Tome's bonuses as its page lists them: each bonus rule with its label and the Event Shop upgrade it needs;
the Alchemy bubbles that are Tome bonuses or count Tome points; the epilogue's bonuses with their shared shape."""

from __future__ import annotations

from idleonwikibot.models._core.field_reads import fields_of
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.account.tome.tome_rules import (
    TomeBonusRule,
    TomeBubble,
    TomeEpilogueRow,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.tome.tome_bonus_repo import TomeBonusRepo
from idleonwikibot.repos.account.tome.tome_rules_facts import TomeRulesFacts
from idleonwikibot.repos.events.event_shop.event_shop_upgrade_repo import (
    EventShopUpgradeRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_4.tome_epilogue.tome_epilogue_bonus_repo import (
    TomeEpilogueBonusRepo,
)

#: What a bubble's text says when it grows with the Tome.
TOME_POINTS = "Tome Completion Points"


class TomeBonusRuleRepo(Repository[TomeBonusRule]):
    """Each bonus of ``Summoning("TomeBonus")`` (`TomeRulesFacts`), by its number."""

    place = Place("Tome")

    tome_rules: TomeRulesFacts

    def build(self) -> None:
        for found in self.tome_rules.as_list:
            self.add_rows(dict(enumerate(found.bonuses)), key="bonus")


class TomeBonusListingRepoRow(TomeBonusRule):
    """A Tome bonus with the label it is drawn with and the name of the Event Shop upgrade it needs."""

    text: DisplayText | None = None
    upgrade_name: DisplayText | None = None


class TomeBonusListingRepo(Combined[TomeBonusListingRepoRow]):
    """Each bonus of `TomeBonusRuleRepo` with the label it is drawn with and its Event Shop upgrade's name."""

    primary = TomeBonusRuleRepo
    joins = (Join(TomeBonusRepo, on="label", drop=("index",), rename={"bonus": "text"}),
             Join(EventShopUpgradeRepo, by="index", on="upgrade", drop=("index", "description", "price"),
                  rename={"name": "upgrade_name"}))


class TomeBubbleRepo(Repository[TomeBubble]):
    """The bubbles whose value is a Tome bonus (by the rules' bonus keys), then every other bubble whose text
    counts Tome Completion Points, by name."""

    place = Place("Tome")

    tome_rules: TomeRulesFacts
    bubbles: AlchemyBubbleRepo

    def build(self) -> None:
        keys = [one.bubble for found in self.tome_rules.as_list for one in found.bonuses if one.bubble]
        every = self.bubbles.as_list
        chosen = [one for key in keys for one in every if one.bonus_key == key]
        chosen += [one for one in every if one not in chosen and TOME_POINTS in one.description]
        for one in chosen:
            if one.scaling is None:
                self.version.problem(f"bubble {one.name} counts Tome points but has no curve")
                continue
            self.add(str(one.name), TomeBubble.from_record(one, number=one.index + 1, text=one.description))


class TomeEpilogueRepo(Repository[TomeEpilogueRow]):
    """Each epilogue bonus of `TomeEpilogueBonusRepo` with the epilogue's shape (`TomeRulesFacts`), by position."""

    place = Place("Tome")

    tome_rules: TomeRulesFacts
    bonuses: TomeEpilogueBonusRepo

    def build(self) -> None:
        for found in self.tome_rules.as_list:
            for key, one in self.bonuses.items():
                shape = found.epilogue
                self.add(key, TomeEpilogueRow.from_record(one, **fields_of(shape)))
