"""What the Hole's bell can be told to do."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.the_bell.bell_actions import BELL_ACTIONS
from idleonwikibot.models.world_5.the_caverns.the_bell.bell import BellAction
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BellActionRepo(Repository[BellAction]):
    """The bell's four actions, keyed by title, from the ``bell_actions`` code fact, as the screen writes them."""

    place = Place("The Caverns", "The Bell")

    def build(self) -> None:
        found = self.fact(BELL_ACTIONS)
        if found is None:
            return
        for index, (title, text) in enumerate(zip(found.titles, found.texts, strict=True)):
            self.add(title, BellAction.screened(index, title, text, found.ring))
