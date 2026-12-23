"""Every repository at Daily Gifts and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.rule_price import RuleValue as RuleValue
from idleonwikibot.models.account.daily_gifts.daily_gift_calendar import (
    DailyGiftCalendar as DailyGiftCalendar,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_code import (
    DailyGiftCode as DailyGiftCode,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_code_run import (
    DailyGiftCodeRun as DailyGiftCodeRun,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_plushie import (
    DailyGiftPlushie as DailyGiftPlushie,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import (
    DailyGiftBox as DailyGiftBox,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import (
    DailyGiftMiscDraw as DailyGiftMiscDraw,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import (
    DailyGiftPlushieLevel as DailyGiftPlushieLevel,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_rows import (
    DailyGiftReward as DailyGiftReward,
)
from idleonwikibot.models.account.daily_gifts.daily_gift_set import (
    DailyGiftSet as DailyGiftSet,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_calendar_facts import (
    DailyGiftCalendarFacts as DailyGiftCalendarFacts,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_code_history_repo import (
    DailyGiftCodeHistoryRepo as DailyGiftCodeHistoryRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_code_repo import (
    DailyGiftCodeRepo as DailyGiftCodeRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_misc_reward_repo import (
    DailyGiftMiscRewardRepo as DailyGiftMiscRewardRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_plushie_repo import (
    DailyGiftPlushieRepo as DailyGiftPlushieRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_row_repos import (
    DailyGiftBoxRepo as DailyGiftBoxRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_row_repos import (
    DailyGiftPlushieLevelRepo as DailyGiftPlushieLevelRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_row_repos import (
    DailyGiftRewardRepo as DailyGiftRewardRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_rows_with_values import (
    DailyGiftBoxQuantities as DailyGiftBoxQuantities,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_rows_with_values import (
    DailyGiftPlushieLevelsCopies as DailyGiftPlushieLevelsCopies,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_rows_with_values import (
    DailyGiftRewardChances as DailyGiftRewardChances,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_set_repo import (
    DailyGiftSetRepo as DailyGiftSetRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftLevelCopiesRepo as DailyGiftLevelCopiesRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftOddsCapeOwnedRepo as DailyGiftOddsCapeOwnedRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftOddsHatOwnedRepo as DailyGiftOddsHatOwnedRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftOddsNametagOwnedRepo as DailyGiftOddsNametagOwnedRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftOddsRepo as DailyGiftOddsRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftQuantityRepo as DailyGiftQuantityRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftSetsOpenRepo as DailyGiftSetsOpenRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftTopLevelRepo as DailyGiftTopLevelRepo,
)
