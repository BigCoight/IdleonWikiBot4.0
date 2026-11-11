"""The guild bonuses, tasks and Giftbox outcomes as the guild pages list them."""

from __future__ import annotations

from idleonwikibot.models.account.guild_bonuses.guild_listing import (
    GuildBonusListing,
    GuildGiftboxListing,
    GuildTaskListing,
)
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.guild_bonuses.guild_bonus import GuildBonus
from idleonwikibot.repos.account.guild_bonuses.guild_giftbox_facts import (
    GuildGiftboxFacts,
)
from idleonwikibot.repos.account.guild_bonuses.guild_task_repo import GuildTaskRepo
from idleonwikibot.repos.items.item_repo import ItemRepo

#: The guild points a weekly task pays; a daily one pays less.
WEEKLY_GP = pending(30)


class GuildBonusListingRepo(Repository[GuildBonusListing]):
    """Each bonus of `GuildBonus` (the bonus joined to its screen), keyed by name; the bonus it needs is its
    ``req_index`` row of the same list, none where it needs level 0."""

    place = Place("Guild Bonuses")

    bonuses: GuildBonus

    def build(self) -> None:
        rows = self.bonuses.as_list
        for one in rows:
            needed = rows[one.req_index] if one.req_level > 0 and one.req_index < len(rows) else None
            scaling = one.scaling
            self.add(str(one.name), GuildBonusListing.from_record(
                one, name=str(one.name), text=str(one.bonus), x1=scaling.x1 if scaling else None,
                x2=scaling.x2 if scaling else None, form=scaling.func if scaling else None,
                needs=str(needed.name) if needed else None, needs_level=one.req_level,
                required_level=one.req_level if needed else None))


class GuildTaskListingRepo(Repository[GuildTaskListing]):
    """Each task of `GuildTaskRepo`, keyed by name: ``weekly`` where it pays `WEEKLY_GP` or more, else ``daily``. The
    list's placeholder rows are no task and are not keyed."""

    place = Place("Guild Bonuses")

    tasks: GuildTaskRepo

    def build(self) -> None:
        for one in self.tasks.by_key.values():
            self.add(str(one.name), GuildTaskListing.from_record(
                one, kind="weekly" if one.guild_points >= WEEKLY_GP else "daily"))


class GuildGiftboxListingRepo(Repository[GuildGiftboxListing]):
    """Each outcome of `GuildGiftboxFacts`, keyed by its place from 1, with its item's type (`ItemRepo`)."""

    place = Place("Guild Bonuses")

    outcomes: GuildGiftboxFacts
    known_items: ItemRepo

    def build(self) -> None:
        for position, one in enumerate(self.outcomes.as_list, 1):
            item = self.known_items.get(one.item) if one.item else None
            specific = item.specific if item else None
            self.add(str(position), GuildGiftboxListing.from_record(
                one, position=position, type=specific.type if specific else None, low=one.quantity_low,
                high=one.quantity_high, quantity_kind="one" if one.quantity else "range"))
