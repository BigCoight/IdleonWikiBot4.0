"""``Module:Bonuses/data.json``: every bonus the game's stat formulas read, by name, and each named
stat's list of them, so ``{{BonusModifiers|bonuses=Iron Ore Card, Golden Peanut}}`` and
``{{BonusModifiers|stat=Mining Efficiency}}`` draw from the same rows."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.bonus_grants import (
    JOINED,
    bonus_words,
    group_label,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.places import ALL_SYSTEMS
from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
    HIDDEN,
    StatGroup,
    StatListed,
    StatListing,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_listing import (
    BonusListing,
    BonusListingRow,
)
from idleonwikibot.views.plumbing.bonus_index.bonus_names import VialPictures


class BonusShown(d.Shown[BonusListingRow]):
    """The name a bonus is listed by, its system, family, words, page and picture."""

    name: str
    system: str
    family: str = ""
    text: str = ""
    page: str = ""
    picture: str | None = None

    @classmethod
    def of(cls, one: BonusListingRow, source: Source, **given: object) -> BonusShown:
        return super().of(one, source, name=one.listed_name, text=bonus_words(one))


class GroupShown(d.Shown[StatGroup]):
    """A term reading several bonuses, labelled by its system and its first bonus's words."""

    label: str
    bonuses: list[str]

    @classmethod
    def of(cls, one: StatGroup, source: Source, **given: object) -> GroupShown:
        return super().of(one, source, label=group_label(one))


class StatShown(d.Shown[StatListed]):
    """A list's groups, each labelled."""

    groups: list[GroupShown] = []


class Bonuses(d.Subject):
    """``Module:Bonuses/data.json``'s keys: Module:Bonuses reads them by name, and the page has no tables."""

    place = d.Place(ALL_SYSTEMS)

    bonuses = d.Keyed(BonusListing, key="name", row=BonusShown, hidden=(*HIDDEN, *JOINED))
    stats = d.Keyed(StatListing, key="name", row=StatShown)
    vial = d.Keyed(VialPictures, key=None, hidden=("bottle_sprite", "overlay_sprite"))
