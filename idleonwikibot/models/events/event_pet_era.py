"""EventPetEra."""

from __future__ import annotations

from idleonwikibot.facts.events.event_pet_gambles import PetGamble, WishGamble
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import MonsterId


class EventPetEra(Model):
    """A run of builds offering the same gamble, oldest first.

    ``kind`` is ``wish`` or ``pet``; ``event`` the server key of the event the
    build's event shop runs under at the run's first build, where it has one;
    ``published`` as in `FriendBonusEra`.
    """

    kind: str
    first: str
    last: str
    published: str | None
    event: str | None
    wish: WishGamble | None = None
    pet: PetGamble | None = None
    #: The companion the pet gamble gives, by its internal name; None for the wish, whose pet the server
    #: chooses, and for a companion index past ``CompanionDB``.
    companion: MonsterId | None = None
    #: Whether another run's gamble is on the same box: the server counts tries per box, so a later
    #: edition's gamble carries them on.
    carries: bool = False

    def derived(self) -> dict[str, object]:
        """What a try costs, the crystals the screen asks be held (the pet's), the chance the screen shows
        on the first try and on the last before the sure one, and the try that is sure."""
        screen = self.wish or self.pet
        if screen is None:
            return {}
        return {"cost": screen.cost, "least": self.pet.least if self.pet is not None else None,
                "first_chance": 1 / screen.shown_odds(0), "last_chance": 1 / screen.shown_odds(screen.pity - 1),
                "sure": screen.pity}
