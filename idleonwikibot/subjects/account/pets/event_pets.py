"""``Module:EventPets/data.json``: each event pet gamble, by the event edition it ran in.

`EventPetHistoryRepo` gives each run of builds offering the same gamble, with
the event shop's server key at its first build; the edition is the one
``event_editions.toml`` files under that key. A row gives what a try costs in
Pet Crystals, the crystals the screen asks to be held before it opens, the odds
the screen shows on the first try and on the last before the sure one, and the
try that is sure. Tries are counted by the server per gamble (``box``): a later
edition's gamble on the same box carries them on.

The pet the wish (box 501) gives is the server's to choose; the code names it
nowhere, so its name is the notes page's.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.events.event_pet_era import EventPetEra
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.events.event_pet_history_repo import EventPetHistoryRepo


def _editions() -> dict[str, dict[str, Any]]:
    """Each edition of ``event_editions.toml`` by its server key."""
    return {str(one["key"]): one for one in load("event_editions").get("edition", []) if one.get("key")}


def shown_odds(era: EventPetEra, tries: int) -> float:
    """The ``N`` of the ``1 in N`` the screen shows after ``tries`` tries."""
    if era.wish is not None:
        wish = era.wish
        return math.ceil(wish.base / (1 + tries / wish.divide) * 10) / 10
    assert era.pet is not None
    pet = era.pet
    return math.floor(10 * (pet.base - min(pet.cap, tries) / pet.divide) + 0.5) / 10


class EventPets(Subject):
    """Each event pet gamble, by the event edition it ran in."""

    place = Place("Pets")

    # An event page draws its own edition's: edition= chooses it.
    gambles = Table("gamble_rows", key="edition", notes="Data:Event Pets Notes", filters=("edition",))

    def gamble_rows(self) -> list[dict[str, Any]]:
        editions = _editions()
        eras = list(self.source.repo(EventPetHistoryRepo).as_list)
        screens = [era.wish or era.pet for era in eras]
        boxes = [screen.box for screen in screens if screen is not None]
        companions = self.source.repo(CompanionRepo).as_list
        rows: list[dict[str, Any]] = []
        for era in eras:
            screen = era.wish or era.pet
            edition = editions.get(era.event or "")
            if screen is None or edition is None:
                if screen is not None:
                    self.source.version.problem(f"event pet {era.kind} {era.first}: no edition for {era.event!r}")
                continue
            last = screen.pity - 1
            pet = None
            if era.pet is not None and era.pet.pet < len(companions):
                pet = self.source.enemy_name(str(companions[era.pet.pet].id))
            rows.append({
                "edition": f"{edition['event']} {edition['year']}",
                "page": f"Events/{edition['event']}/{edition['year']}",
                "kind": era.kind,
                "pet": pet,
                "cost": screen.cost,
                "least": era.pet.least if era.pet is not None else None,
                "first_chance": 1 / shown_odds(era, 0),
                "last_chance": 1 / shown_odds(era, last),
                "sure": screen.pity,
                "carries": boxes.count(screen.box) > 1,
                "from": era.published,
                "first_build": era.first,
                "last_build": era.last,
            })
        return rows
