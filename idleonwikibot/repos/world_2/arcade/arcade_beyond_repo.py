"""The Arcade Shop's levels past its gold balls, each with the currency its price is taken from."""

from __future__ import annotations

from idleonwikibot.models._core.currency import CountedItem
from idleonwikibot.models.world_2.arcade.arcade_beyond_step import ArcadeBeyondStep
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_2.arcade.arcade_level_step_repo import ArcadeLevelStepRepo
from idleonwikibot.repos.world_2.arcade.arcade_overrides import arcade_currencies


class ArcadeBeyondRepo(Repository[ArcadeBeyondStep]):
    """`ArcadeLevelStepRepo`'s levels joined with ``arcade_currencies.toml``: each counter's item, or
    its name where no item holds it. **A counter the file does not name, or names an item the build
    lacks, is a problem**, which holds the page."""

    place = Place("Arcade")

    steps: ArcadeLevelStepRepo
    item_list: ItemRepo

    def build(self) -> None:
        named = {one.counter: one for one in arcade_currencies()}
        for step in self.steps.as_list:
            entry = named.get(step.currency)
            if entry is None:
                self.version.problem(f"arcade_currencies names no counter {step.currency}")
                return
            if isinstance(entry, CountedItem) and self.item_list.get(entry.item) is None:
                self.version.problem(f"arcade_currencies: counter {step.currency} names {entry.item}, not in this build")
                return
            self.add(str(step.level), ArcadeBeyondStep(
                level=step.level, price=step.price, currency=entry.currency, multiplier=step.multiplier))
