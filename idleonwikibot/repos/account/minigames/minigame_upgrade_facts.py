"""The Hoops and Darts minigames' upgrades."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.facts.account.minigames.minigame_upgrades import MINIGAME_UPGRADES
from idleonwikibot.models.account.minigames.minigame_upgrade import MinigameUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class MinigameUpgradeFacts(Repository[MinigameUpgrade]):
    """``_customblocks.minigame_upgrades``, keyed ``minigame:index``.

    Upgrade ``index`` keeps its level at ``OptionsListAccount[level_slot + index]``.
    """
    place = Place("Minigames")
    #: The one minigame a kind of it holds; every minigame where None.
    minigame: ClassVar[str | None] = None

    def build(self) -> None:
        found = self.fact(MINIGAME_UPGRADES)
        if found is None:
            return
        for minigame in found.minigames:
            if self.minigame is not None and minigame.minigame != self.minigame:
                continue
            for index, text in enumerate(minigame.upgrades):
                try:
                    row = MinigameUpgrade(
                        minigame=minigame.minigame,
                        index=index,
                        text=text,
                        level_slot=minigame.level_slot + index,
                    )
                except ValueError as error:
                    self.version.problem(f"{MINIGAME_UPGRADES.name} {minigame.minigame} {index}: {error}")
                    continue
                self.add(f"{row.minigame}:{index}", row)
