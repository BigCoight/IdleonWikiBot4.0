"""PetMartGemHistory."""

from __future__ import annotations

from datetime import datetime, timedelta

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.logic.rule_environment import Environment
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.account.pet_mart.pet_mart_gem_rule import PET_MART_GEMS
from idleonwikibot.models.overrides.tables.pet_mart_gem_multipliers import (
    PetMartGemMultipliersFile,
    PetMartGemPeriod,
)
from idleonwikibot.models.plumbing.server.pet_mart_gem_day import (
    MultiplierFrom,
    PetMartGemDay,
)
from idleonwikibot.models.plumbing.server.server_documents import TournamentDay
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import HISTORY

#: The rule's branch, and the server variable its page input stands for.
RULE, MULTIPLIER = "GemRewardfromPetMart", "GemPM_x"
#: The first shop day.
FIRST_DAY = bot_parameter(1, why="shop days count from 1: the screen offers the gems only where 1 <= getShopDay()")
#: A shop day's length: the server's tournament document rolls over once a day.
DAY = timedelta(days=1)
#: The hours Pacific Time runs behind UTC at most (standard time): a rollover at this UTC hour or
#: later falls on the same date in Pacific Time as in UTC, in standard and daylight time alike.
PACIFIC_BEHIND = bot_parameter(8, why="Pacific standard time is UTC-8, the furthest Pacific Time runs behind UTC")


class PetMartGemHistoryRepo(Repository[PetMartGemDay]):
    """The Pet Mart's free gems on every shop day from the first to the newest recorded, keyed by day.

    Each amount is the game's rule run at the day; the multiplier is the day's
    recorded ``GemPM_x``, else a hand-kept period's, else the server's current one.
    The date is the Pacific Time date the day starts on, counted back from the newest
    recorded day's rollover (``upd``); a rollover before ``PACIFIC_BEHIND`` UTC is refused,
    since its Pacific date would then be the UTC date's eve.
    """

    days = Section(TournamentDay, HISTORY, entry="days")
    variables: ServerVarRepo
    place = Place("Server")

    def build(self) -> None:
        rule = self.rule(PET_MART_GEMS, RULE)
        recorded = sorted(self.days.values(), key=_day)
        current = self.variables.get(MULTIPLIER)
        if rule is None or not recorded or current is None:
            return
        anchor, now = recorded[-1], current.number()
        if anchor.updated is None or now is None:
            self.version.problem(f"PetMartGemHistoryRepo: day {anchor.shop_day} has no rollover, or {MULTIPLIER} no number")
            return
        periods = self._periods(recorded)
        start, built = datetime.fromisoformat(anchor.updated), environment(self)
        if start.hour < PACIFIC_BEHIND:
            self.version.problem(f"PetMartGemHistoryRepo: the rollover {anchor.updated} falls on another date in Pacific Time")
            return
        for day in range(FIRST_DAY, anchor.shop_day + 1):
            multiplier, said = _multiplier(day, recorded, periods, now)
            try:
                gems = gems_on(rule, built, day, multiplier)
            except RuleRefused as error:
                self.refused(f"day {day}", error)
                return
            opens = start - (anchor.shop_day - day) * DAY
            self.add(str(day), PetMartGemDay(shop_day=day, date=opens.date().isoformat(), gems=gems,
                                             multiplier=multiplier, multiplier_from=said))

    def _periods(self, recorded: list[TournamentDay]) -> list[PetMartGemPeriod]:
        """The hand-kept periods, each refused where it runs backwards, overlaps, or a record contradicts it."""
        kept: list[PetMartGemPeriod] = []
        for period in sorted(override_file(PetMartGemMultipliersFile).period, key=_first):
            said = f"pet_mart_gem_multipliers: days {period.first} to {period.last}"
            held = {line.gem_pm for line in recorded
                    if period.first <= line.shop_day <= period.last and line.gem_pm is not None}
            if period.first > period.last or period.first < FIRST_DAY:
                self.version.problem(f"{said} is not a run of shop days")
            elif kept and period.first <= kept[-1].last:
                self.version.problem(f"{said} overlap days {kept[-1].first} to {kept[-1].last}")
            elif held - {period.multiplier}:
                self.version.problem(f"{said}: recorded {MULTIPLIER} {sorted(held)}, not {period.multiplier}")
            else:
                kept.append(period)
        return kept


def _multiplier(
    day: int, recorded: list[TournamentDay], periods: list[PetMartGemPeriod], current: float
) -> tuple[float, MultiplierFrom]:
    line = next((one for one in recorded if one.shop_day == day), None)
    if line is not None and line.gem_pm is not None:
        return line.gem_pm, MultiplierFrom.RECORDED
    for period in periods:
        if period.first <= day <= period.last:
            return period.multiplier, MultiplierFrom.OVERRIDE
    return current, MultiplierFrom.CURRENT


def _day(line: TournamentDay) -> int:
    return line.shop_day


def _first(period: PetMartGemPeriod) -> int:
    return period.first


def gems_on(rule: GameRule, built: Environment, day: int, multiplier: float) -> int:
    """The rule at ``day`` and ``multiplier``: the generator seeded and drawn as the rule does it; the rule rounds."""
    return whole(rule.at(built, day, multiplier=multiplier))
