"""What the Hole's bell can be told to do."""

from __future__ import annotations

from idleonwikibot.facts.world_5.the_caverns.the_bell.bell_actions import BELL_ACTIONS
from idleonwikibot.models.world_5.the_caverns.the_bell.bell import BellAction
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BellActionRepo(Repository[BellAction]):
    """The bell's four actions, keyed by title, from the ``bell_actions`` code fact.

    The title and text are the bell screen's own. The text's ``{`` is written as
    the levels a ring gives, as the screen writes it; its ``}``, the clean's
    chance, moves with the methods unlocked and is left out, its ``%`` kept.
    """

    place = Place("The Caverns", "The Bell")

    def build(self) -> None:
        found = self.fact(BELL_ACTIONS)
        if found is None:
            return
        for index, (title, text) in enumerate(zip(found.titles, found.texts, strict=True)):
            self.add(title, BellAction(index=index, name=title,
                                       description=text.replace("{", found.ring).replace("}", "")))
