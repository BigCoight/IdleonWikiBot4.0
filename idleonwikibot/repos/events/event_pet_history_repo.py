"""The event pet gambles across every archived build."""

from __future__ import annotations

from pathlib import Path
from typing import Any, ClassVar

from idleonwikibot import paths
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.store import history
from idleonwikibot.facts.events.event_pet_gambles import (
    EVENT_PET_GAMBLES,
    PetGamble,
    WishGamble,
)
from idleonwikibot.models.events.event_pet_era import EventPetEra
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.history_runs import runs, stored
from idleonwikibot.repos._core.places import Place

#: The two screens, as the record names them.
KINDS = ("wish", "pet")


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

    def build(self) -> None:
        own = self.version.fact_records().get(EVENT_PET_GAMBLES.name) or {}
        root = self.history_root or paths.reading(history.folder(EXPORTED_ROOT))
        builds = stored(self, history.EVENT_PETS, root, own)
        events = _events(root)
        for kind in KINDS:
            screens = [(build, day, (record or {}).get(kind)) for build, day, record in builds]
            for first, last, day, screen in runs(screens):
                if screen is None:
                    continue
                self.add(f"{kind} {first}", EventPetEra(
                    kind=kind, first=first, last=last, published=day, event=events.get(first),
                    wish=WishGamble.from_entry(screen) if kind == "wish" else None,
                    pet=PetGamble.from_entry(screen) if kind == "pet" else None))


def _events(root: Path) -> dict[str, Any]:
    """The event shop's server key by build, where the build runs one."""
    return {
        str(one["build"]): (one.get(history.EVENT_SHOP[1]) or {}).get("event")
        for one in history.read(root / history.EVENT_SHOP[0])
    }
