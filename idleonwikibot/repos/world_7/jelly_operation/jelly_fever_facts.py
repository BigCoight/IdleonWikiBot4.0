"""The Jelly Operator's fevers."""

from __future__ import annotations

from idleonwikibot.facts.world_7.jelly_operation.jelly_screen import JELLY_SCREEN
from idleonwikibot.models.world_7.jelly_operation.jelly_fever import JellyFever
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class JellyFeverFacts(Repository[JellyFever]):
    """The Feverizer's fevers, in the order its levels unlock them, keyed by
    their index, from the ``jelly_screen`` code fact.

    A build extracted before the fact existed holds nothing here.
    """

    place = Place("Jelly Operation")

    def build(self) -> None:
        screen = self.fact(JELLY_SCREEN)
        if screen is None:
            return
        for index, (name, effect) in enumerate(zip(screen.fever_names, screen.fever_effects, strict=True)):
            self.add(str(index), JellyFever(index=index, name=name, effect=effect))
