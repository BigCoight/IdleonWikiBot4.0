"""EventPetEra."""

from __future__ import annotations

from idleonwikibot.facts.events.event_pet_gambles import PetGamble, WishGamble
from idleonwikibot.models._core.base import Model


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
