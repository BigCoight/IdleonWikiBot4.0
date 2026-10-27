"""The levels past the Arcade Shop's gold balls, each with the currency the page names."""

from __future__ import annotations

from idleonwikibot.models.world_2.arcade.arcade_beyond_step import ArcadeBeyondStep
from idleonwikibot.models.world_2.arcade.arcade_currency import (
    ArcadeCurrency,
    ArcadeCurrencyItem,
)
from idleonwikibot.repos._core.overrides.rows import override_rows
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.world_2.arcade.arcade_level_step_repo import ArcadeLevelStepRepo


def arcade_currencies() -> tuple[ArcadeCurrency, ...]:
    """``overrides/names/arcade_currencies.toml``, typed."""
    return override_rows("arcade_currencies", "currency", ArcadeCurrency)


class ArcadeBeyondView(View[ArcadeBeyondStep]):
    """`ArcadeLevelStepRepo`'s levels joined with ``arcade_currencies.toml``: each counter's item,
    or its name where no item holds it. **A counter the file does not name, or names an item the
    build lacks, is a problem**, which holds the page."""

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
            if isinstance(entry, ArcadeCurrencyItem) and self.item_list.get(entry.item) is None:
                self.version.problem(f"arcade_currencies: counter {step.currency} names {entry.item}, not in this build")
                return
            self.add(str(step.level), ArcadeBeyondStep(
                level=step.level, price=step.price, multiplier=step.multiplier,
                item=entry.item if isinstance(entry, ArcadeCurrencyItem) else None,
                name=None if isinstance(entry, ArcadeCurrencyItem) else entry.name,
            ))
