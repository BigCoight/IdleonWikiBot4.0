"""What each listed bonus's generated notes say, as data: the page's words are `core/wiki/effect_notes.py`'s.

``summed``: the row's text shows its own multiplier where the code adds it to one percentage sum
(`core.bonuses.text_effect`), unless a person judged the text to agree (``overrides/names/text_effect.toml``).

``multiplies``: a rule the game multiplies into one worn total alone (`FACTORS`: the Silver Jellyfish's Obol MISC
scales only what obols add, ``TotalStatsDN2``) reads as if it scaled more, so the bonus read through it says
what it multiplies. ``last_only``: a total the game sets anew from each row rather than
adding the rows up, the Cape Vine's ``CapeVineBonTOT`` where ``cape_vine_rules`` records a ``stat_start`` other
than the total (each stat set from the Hat Rack's total plus one cape's). Where the capes add up, none.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.bonuses.stacking import term_stacking
from idleonwikibot.core.bonuses.text_effect import (
    SUMMED,
    Mismatch,
    judgements,
    mismatches,
)
from idleonwikibot.models._core.base import Model
from idleonwikibot.models.items.worn_stat import WornTotal
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import BonusKey, StatBonus
from idleonwikibot.repos._core.places import Place, place_of
from idleonwikibot.repos._core.registry import by_name
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_entry_repo import BonusEntryRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_4.cape_vine.cape_vine_rules_facts import CapeVineRulesFacts
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import (
    HiddenCap,
    HiddenCaps,
    Loaded,
)
from idleonwikibot.views.upgrade_caps import Cap, system_caps

#: The rules (``block.dispatch``) a worn stat's rule multiplies into one worn total alone, each with the
#: total and what the page calls the rows it sums. `factor_read` checks a rule's code reads one.
FACTORS = {"MenagerieStuff.ObolMISCmulti": (WornTotal.OBOLS, "obols")}


def factor_read(code: str, factor: str) -> bool:
    """Whether the rule ``code`` reads the factor rule ``factor`` (``block.dispatch``)."""
    block, _, dispatch = factor.partition(".")
    return any(term.kind == "call" and term.name == block and term.args and str(term.args[0]) == dispatch
               for term in term_stacking(code))


def factored(stats: list[StatBonus]) -> dict[BonusKey, str]:
    """Each bonus read through a `FACTORS` rule, with what the page calls the rows that rule multiplies."""
    return {grant.bonus: FACTORS[grant.via][1] for stat in stats for grant in stat.grants if grant.via in FACTORS}


def summed(stats: list[StatBonus]) -> dict[tuple[str, str], Mismatch]:
    """Each row, by repository and key, whose text shows its own multiplier where the code adds it to one
    percentage sum; none a person judged to agree."""
    agreed = [one for one in judgements() if one.kind == "agrees"]
    return {(found.repository, found.key): found for found in mismatches(stats)
            if found.kind == SUMMED and not any(one.covers(found) for one in agreed)}


class LastOnly(Model):
    """The stats a worn total sets anew from each row, and the system of the total each starts from."""

    stats: list[str]
    starts_from: str


class BonusNote(Model):
    """What a listed bonus's generated notes say (`core/wiki/effect_notes.py` writes them)."""

    summed: Mismatch | None = Field(default=None, exclude=True)
    multiplies: str | None = Field(default=None, exclude=True)
    last_only: LastOnly | None = Field(default=None, exclude=True)
    hidden_caps: list[HiddenCap] = Field(default=[], exclude=True)
    upgrade_caps: tuple[Cap, ...] = Field(default=(), exclude=True)


class BonusNotes(View[BonusNote]):
    """Each bonus `BonusEntryRepo` holds, by its key there, with what its generated notes say."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    entries: BonusEntryRepo
    stats: StatBonusRepo
    worn: WornItemRepo
    set_anew: CapeVineRulesFacts
    caps: HiddenCaps

    def build(self) -> None:
        stats = self.stats.as_list
        texts, factors, totals = summed(stats), factored(stats), self._last_only(stats)
        systems = system_caps(Loaded(self.version))
        for one in self.entries.as_list:
            self.add(one.bonus.listed, BonusNote(summed=texts.get((one.repository, one.key)),
                                                 multiplies=factors.get(one.bonus), last_only=totals.get(one.bonus),
                                                 hidden_caps=self.caps.of_bonus(one.bonus),
                                                 upgrade_caps=systems.get(f"{one.repository}|{one.key}", ())))

    def _last_only(self, stats: list[StatBonus]) -> dict[BonusKey, LastOnly]:
        """Each bonus of a total the game sets anew from each row.

        Raises:
            ValueError: If the total a rule sets from is no `WornTotal` that rows fill.
        """
        filled = {worn.total: worn.repository for worn in self.worn.as_list}
        found: dict[BonusKey, LastOnly] = {}
        for rule in (one for one in self.set_anew.as_list if not one.stats_add_up):
            total, start_total = rule.total.rpartition(".")[2], rule.stat_start.rpartition(".")[2]
            start = filled.get(WornTotal(start_total))
            if start is None:
                raise ValueError(f"{rule.total} is set from {rule.stat_start}, which no worn row fills")
            last = LastOnly(stats=rule.stats, starts_from=place_of(by_name(start)).system)
            found |= {grant.bonus: last for stat in stats for grant in stat.grants if grant.term.startswith(f"{total}[")}
        return found
