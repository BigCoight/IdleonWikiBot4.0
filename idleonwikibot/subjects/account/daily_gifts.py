"""``Module:Daily Gifts/data.json``: the Daily Gifts sets, rewards, plushies and codes, and the
numbers the module's calendar draws each day from.

- **Calendar** (`DailyGiftCalendarFacts`): the game's day, its week and its daily draw; the module
  runs them on the date it is read on, so the calendar needs no data sent per day.
- **Sets open** and **top level** (`SetsAvailable`, `PlushieLvMax`): how many sets the draw picks
  from, and a plushie's top level.
- **Sets** (`DailyGiftSetRepo`): each set's rewards, its four bonuses with how each applies, and the
  totals its bonus colours step at.
- **Rewards** (`DailyGiftRewardChances`): each set's rewards with their chances in a box.
- **Boxes** (`DailyGiftBoxQuantities`): each box type the calendar draws, with how many rewards it gives.
- **Plushies** (`DailyGiftPlushieRepo`) and **plushie levels** (`DailyGiftPlushieLevelsCopies`): each
  plushie's set, and each level's bonus with the copies it needs.
- **Misc** (`DailyGiftMiscRewardRepo`): what the ``Misc`` reward gives: one item at a chance, else the
  other, each with the fewest and most it gives.
- **Codes** (`DailyGiftCodeHistoryRepo`): every code the code screen has held, with its text and the
  days it was accepted, the oldest first.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.core.wiki.words import dated, span
from idleonwikibot.models.account.daily_gifts.daily_gift_code_run import DailyGiftCodeRun
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.daily_gifts.daily_gift_calendar_facts import (
    DailyGiftCalendarFacts,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_code_history_repo import (
    DailyGiftCodeHistoryRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_misc_reward_repo import (
    DailyGiftMiscRewardRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_plushie_repo import (
    DailyGiftPlushieRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_rows_with_values import (
    DailyGiftBoxQuantities,
    DailyGiftPlushieLevelsCopies,
    DailyGiftRewardChances,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_set_repo import DailyGiftSetRepo
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftSetsOpenRepo,
    DailyGiftTopLevelRepo,
)

#: What a code's availability ends with while the newest build still holds it.
CURRENT = "Current"


class CodeShown(d.Shown[DailyGiftCodeRun]):
    """A code with the days it was accepted: ``December 13, 2026 – Current``."""

    availability: str

    @classmethod
    def of(cls, one: DailyGiftCodeRun, source: Source, **given: object) -> CodeShown:
        end = CURRENT if one.current else dated(one.ended, one.last)
        return super().of(one, source, availability=span(dated(one.published, one.first), end))


class DailyGifts(Subject):
    """The Daily Gifts tables and the calendar's numbers, data only: ``Module:Daily Gifts`` lays them out."""

    place = Place("Daily Gifts")
    table_notes = False

    sets = Values(DailyGiftSetRepo, key="set")
    rewards = Values(DailyGiftRewardChances, group="set")
    boxes = Values(DailyGiftBoxQuantities, key="box")
    plushies = Table(DailyGiftPlushieRepo, key="plushie", fields=("set", "name", "rarity"))
    plushie_levels = Values(DailyGiftPlushieLevelsCopies, group="plushie")
    codes = Table(DailyGiftCodeHistoryRepo, key="code", row=CodeShown, notes=False,
                  hidden=("first", "last", "published", "ended", "current"))
    calendar = Values(DailyGiftCalendarFacts)
    sets_open = Values(DailyGiftSetsOpenRepo)
    top_level = Values(DailyGiftTopLevelRepo)
    misc = Values(DailyGiftMiscRewardRepo)
