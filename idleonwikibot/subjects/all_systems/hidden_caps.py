"""``Module:HiddenCaps/data.json``: every bonus the game stops counting short of what it shows, in one table,
with what it gives and where it stops. The notes are those of each bonus's own page (`CappedBonuses`)."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.upgrade_caps import capped_note
from idleonwikibot.repos._core.places import ALL_SYSTEMS
from idleonwikibot.subjects._core.bonus_shown import HIDDEN, JOINED, BonusShown
from idleonwikibot.views.plumbing.bonus_index import index as bonus_views


class CappedShown(d.Shown[bonus_views.CappedListing]):
    """A capped bonus as the Bonuses page writes it, and the note on where it stops."""

    name: str
    system: str
    family: str
    page: str
    text: str
    cap_note: str

    @classmethod
    def of(cls, one: bonus_views.CappedListing, source: Source, **given: object) -> CappedShown:
        shown = BonusShown.of(one, source)
        return super().of(one, source, name=shown.name, text=shown.text, cap_note=capped_note(one), **given)


class HiddenCaps(d.Subject):
    """``Module:HiddenCaps/data.json``: one table, a section per system."""

    place = d.Place(ALL_SYSTEMS)

    caps = d.Table(bonus_views.CappedBonuses, key="name", row=CappedShown, order=("family", "system"), notes=False,
                   filters=("system",), hidden=(*HIDDEN, *JOINED))
