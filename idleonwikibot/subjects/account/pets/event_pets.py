"""``Module:EventPets/data.json``: each event pet gamble, by the event edition it ran in.

`EventPetHistoryRepo` gives each run of builds offering the same gamble, with the event shop's server
key at its first build; the edition is the one ``event_editions.toml`` files under that key. A row
gives what a try costs in Pet Crystals, the crystals the screen asks to be held before it opens, the
odds the screen shows on the first try and on the last before the sure one, and the try that is sure.
Tries are counted by the server per gamble (``box``): a later edition's gamble on the same box carries
them on.

A run whose first build runs no event shop has no edition and is left out; an event key no edition
files refuses the page, naming the key.

The pet the wish (box 501) gives is the server's to choose; the code names it nowhere, so its name is
the notes page's.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.overrides.wiki.event_editions import EventEditionsFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos.events import index as events


class GambleShown(d.Shown[events.EventPetEra]):
    """A gamble's edition and its page, as ``event_editions.toml`` names them."""

    edition: str
    page: str

    @classmethod
    def of(cls, one: events.EventPetEra, source: Source, **given: object) -> GambleShown:
        edition = override_file(EventEditionsFile).edition_of(one.event)
        return super().of(one, source, edition=edition.title, page=edition.page)


class EventPets(d.Subject):
    """Each event pet gamble, by the event edition it ran in."""

    place = d.Place("Pets")

    # An event page draws its own edition's: edition= chooses it.
    gambles = d.Table(events.EventPetHistoryRepo, key="edition", row=GambleShown, notes="Data:Event Pets Notes",
                      filters=("edition",), where="event", names={"first": "first_build", "last": "last_build", "published": "from", "companion": "pet",
                             "first_chance": "first_chance", "last_chance": "last_chance"},
                      hidden=("event", "wish", "pet"), written=("companion", "carries"))
