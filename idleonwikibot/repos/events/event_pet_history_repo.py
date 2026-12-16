"""The event pet gambles across every archived build."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.store import generated_files, history
from idleonwikibot.facts.events.event_pet_gambles import (
    EVENT_PET_GAMBLES,
    EventPetGamblesRecord,
    PetGamble,
    WishGamble,
)
from idleonwikibot.models._core.types import MonsterId
from idleonwikibot.models.events.event_pet_era import EventPetEra
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.history_runs import (
    Run,
    Stored,
    runs,
    stored,
    texts_by_build,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo


#: The two screens, as the record names them.
class EventPetHistoryRepo(Repository[EventPetEra]):
    """One row per run of builds offering the same gamble, keyed ``<kind> <first build>``.

    **The history is the records before this build in
    ``exported/history/event_pets.json``, and this build's own** (its
    `_customblocks`); the event a run belongs to is the event shop's server key
    in ``exported/history/event_shop.json`` at the run's first build.
    """

    sections = (FACTS_SECTION,)
    place = Place("Events")

    #: Where the history files are. The project's; a test points it elsewhere.
    history_root: ClassVar[Path | None] = None

    companions: CompanionRepo

    def build(self) -> None:
        own = self.version.fact_records().get(EVENT_PET_GAMBLES.name) or {}
        root = self.history_root or generated_files.place(history.folder(EXPORTED_ROOT))
        builds = stored(self, history.EVENT_PETS, root, own, EventPetGamblesRecord)
        events = texts_by_build(root, history.EVENT_SHOP, "event")
        wishes = [Stored(one.build, one.day, one.value.wish if one.value else None) for one in builds]
        pets = [Stored(one.build, one.day, one.value.pet if one.value else None) for one in builds]
        boxes = [one.value.box for one in runs(wishes) if one.value is not None]
        boxes += [one.value.box for one in runs(pets) if one.value is not None]
        companions = self.companions.as_list
        for run in runs(wishes):
            if run.value is not None:
                self._add("wish", run, events, boxes.count(run.value.box) > 1, wish=run.value)
        for found in runs(pets):
            if found.value is not None:
                companion = MonsterId(companions[found.value.pet].id) if found.value.pet < len(companions) else None
                self._add("pet", found, events, boxes.count(found.value.box) > 1, pet=found.value, companion=companion)

    def _add(self, kind: str, run: Run[WishGamble] | Run[PetGamble], events: dict[str, str | None], carries: bool,
             wish: WishGamble | None = None, pet: PetGamble | None = None, companion: MonsterId | None = None) -> None:
        self.add(f"{kind} {run.first}", EventPetEra.from_record(run, kind=kind, event=events.get(run.first), wish=wish,
                                                                pet=pet, companion=companion, carries=carries))

