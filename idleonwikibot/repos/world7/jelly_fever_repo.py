"""The Jelly Operator's fevers."""

from __future__ import annotations

from idleonwikibot.models.world7.jelly_fever import JellyFever
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import code_fact


class JellyFeverRepo(Repository[JellyFever]):
    """The Feverizer's fevers, in the order its levels unlock them, keyed by
    their index, from the ``jelly_screen`` code fact.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        screen = code_fact(self, "jelly_screen")
        if screen is None:
            return
        for index, (name, effect) in enumerate(zip(screen["fever_names"], screen["fever_effects"], strict=True)):
            self.add(str(index), JellyFever(index=index, name=name, effect=effect))
