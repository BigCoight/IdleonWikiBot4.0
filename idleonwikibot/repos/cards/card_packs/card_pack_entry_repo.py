"""Each card pack the inventory opens, with its passes and the outcomes of one pass."""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome
from idleonwikibot.models.cards.card_packs.card_pack_odds import CardPack
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_packs.card_pack_facts import CardPackFacts
from idleonwikibot.repos.cards.card_packs.pack_tests import PackTests
from idleonwikibot.repos.events.event_box_facts import EventBoxFacts

#: The item ids of card packs share this prefix; `EventBoxFacts` holds the packs the inventory opens through
#: an event-box function under it.
PACK = "CardPack"


class CardPackEntryRepo(Repository[CardPack]):
    """One row per pack, keyed by its item id, in id order.

    `CardPackFacts` holds the packs the inventory opens in place, each with its passes; `EventBoxFacts`
    those it opens through an event-box function, whose loop it does not record. Those make one pass more
    than the highest pass a test of theirs singles out (``3!=u``: the fourth card is the boss card), found by
    running each test over the pass numbers (`PackTests.passes_named`); a pack with no pass test is reported
    and makes one.
    """

    sections = ()
    place = Place("Card Packs")

    packs: CardPackFacts
    boxes: EventBoxFacts

    def build(self) -> None:
        tests = PackTests(self)
        outcomes: dict[str, list[RollOutcome]] = defaultdict(list)
        passes: dict[str, int] = {}
        for one in self.packs.as_list:
            outcomes[one.pack].append(one)
            passes[one.pack] = one.passes
        for box in self.boxes.as_list:
            if box.box.startswith(PACK):
                outcomes[box.box].append(box)
        for pack in sorted(outcomes):
            count = passes.get(pack) or tests.passes_named(outcomes[pack])
            if count is None:
                self.version.problem(f"card pack {pack}: no pass test, so one pass is assumed")
            self.add(pack, CardPack(pack=pack, passes=count or 1, outcomes=outcomes[pack]))
