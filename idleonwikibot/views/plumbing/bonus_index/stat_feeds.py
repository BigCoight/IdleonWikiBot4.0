"""What feeds each stat: every bonus its formula reads, by the term reading it, named among that stat's
bonuses alone (`StatFeeds`).

The bonuses are `BonusListing`'s rows; the stat's grants `StatBonusRepo`'s. A page drawing one stat's
sources (a max level's, a God Rank's) reads its feeds here and writes their words itself.
"""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.plumbing.bonus_index.bonus_feeds import feeds_of
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListing,
    BonusListingRow,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import bonus_names


class StatFeed(Model):
    """One bonus a stat's formula reads: the term reading it, its name among that stat's bonuses, its row."""

    term: str
    name: str
    bonus: BonusListingRow

    @property
    def item(self) -> str | None:
        """The bonus's name before it was told apart among the stat's, where telling apart changed it."""
        return self.bonus.base if self.bonus.base != self.name else None


class StatFed(Model):
    """One stat's feeds, in the order its grants read them, one per term."""

    stat: str
    feeds: list[StatFeed]


class StatFeeds(View[StatFed]):
    """Each stat `StatBonusRepo` holds, by its rule, with the bonuses feeding it."""

    sections = ()
    place = Place("Bonus Index")
    source = "derived"

    stats: StatBonusRepo
    listing: BonusListing

    def build(self) -> None:
        for stat in self.stats.as_list:
            self.add(stat.id, StatFed(stat=stat.id, feeds=stat_feeds(self.listing, stat)))

    def of_stat(self, stat: str) -> list[StatFeed]:
        """The feeds of the stat whose rule is ``stat``; none where the build has no such stat."""
        fed = self.get(stat)
        return fed.feeds if fed is not None else []

    def feed(self, stat: str, term: str) -> StatFeed | None:
        """The bonus the stat whose rule is ``stat`` reads by ``term``, where it reads one."""
        return next((one for one in self.of_stat(stat) if one.term == term), None)


def stat_feeds(listing: BonusListing, stat: StatBonus) -> list[StatFeed]:
    """The bonuses feeding ``stat`` that the listing holds, one per term (a term read twice keeps its
    first place and its last bonus), each named among the stat's bonuses alone."""
    held = {grant.bonus: found for grant in stat.grants if (found := listing.get(grant.bonus.listed)) is not None}
    names = bonus_names({bonus: row.base for bonus, row in held.items() if row.base is not None}, feeds_of([stat]))
    by_term: dict[str, StatFeed] = {}
    for grant in stat.grants:
        row = held.get(grant.bonus)
        if row is not None and row.base is not None:
            by_term[grant.term] = StatFeed(term=grant.term, name=names[grant.bonus], bonus=row)
    return list(by_term.values())
