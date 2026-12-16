"""``Module:Bonuses/data.json``: every bonus the game's stat formulas read, by name, and each named
stat's list of them, so ``{{BonusModifiers|bonuses=Iron Ore Card, Golden Peanut}}`` and
``{{BonusModifiers|stat=Mining Efficiency}}`` draw from the same rows."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.repos._core.places import ALL_SYSTEMS
from idleonwikibot.subjects._core.bonus_shown import (
    HIDDEN,
    JOINED,
    BonusShown,
    GroupShown,
)
from idleonwikibot.views.plumbing.bonus_index import index as bonus_views


class StatShown(d.Shown[bonus_views.StatListed]):
    """A list's groups, each labelled."""

    groups: list[GroupShown] = []


class Bonuses(d.Subject):
    """``Module:Bonuses/data.json``'s keys: Module:Bonuses reads them by name, and the page has no tables."""

    place = d.Place(ALL_SYSTEMS)

    bonuses = d.Keyed(bonus_views.BonusListing, key="name", row=BonusShown, hidden=(*HIDDEN, *JOINED))
    stats = d.Keyed(bonus_views.StatListing, key="name", row=StatShown)
    vial = d.Keyed(bonus_views.VialPictures, key=None, hidden=("bottle_sprite", "overlay_sprite"))
