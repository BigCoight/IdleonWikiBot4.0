"""What an item hands out when its use rolls."""

from __future__ import annotations

import re
from typing import TypedDict

from idleonwikibot.facts._core.roll_leaf import (
    ItemFamily,
    RolledNumber,
    outcome_fields,
    stepped_quantity,
)
from idleonwikibot.facts.items.item_uses import ITEM_USES
from idleonwikibot.models.items.item_use_outcome import ItemUseOutcome
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: A computed item that is a random pick from one `RANDOlist` entry. Matched
#: against the code fact's own text of the expression, not the bundle.
FROM_RANDO = re.compile(r"RANDOlist\[(\d+)\]")


class ItemUseOutcomeRepo(Repository[ItemUseOutcome]):
    """`_customblocks.item_uses`, one row per outcome, keyed ``item:index``.

    An outcome whose item is picked from a `RANDOlist` entry carries that
    entry's items as its pool: `GemP19` gives one of `RANDOlist[77]`'s boss
    obols.
    """
    place = Place("Items", plumbing=True)
    #: It reaches other repositories through the loader.
    source = "derived"

    def build(self) -> None:
        found = self.fact(ITEM_USES)
        if found is None:
            return
        for use in found.items:
            for index, leaf in enumerate(use.outcomes):
                try:
                    outcome = ItemUseOutcome(
                        index=index,
                        used=use.item,
                        account_slot=leaf.slot,
                        **_times(leaf.times),
                        **outcome_fields(leaf),
                        item_pool=self._pool(leaf.item),
                        quantity_stepped=stepped_quantity(leaf),
                    )
                except ValueError as error:
                    self.version.problem(f"{ITEM_USES.name} {use.item} {index}: {error}")
                    continue
                self.add(f"{use.item}:{index}", outcome)


    def _pool(self, item: str | ItemFamily | None) -> list[str]:
        """The items a pick from one `RANDOlist` entry chooses among, if it is one."""
        if not isinstance(item, ItemFamily) or item.computed is None:
            return []
        entries = set(FROM_RANDO.findall(item.computed))
        if len(entries) != 1:
            return []
        index = int(entries.pop())
        if not self.version.has_section(RandoListRepo.sections[0]):
            return []
        rando = RandoListRepo.load(self.version)
        if index >= len(rando):
            self.version.problem(f"{ITEM_USES.name}: RANDOlist has no entry {index}")
            return []
        return list(rando.at(index).elements)


class _Times(TypedDict, total=False):
    """A loop's count as :class:`ItemUseOutcome`'s fields."""

    times: float
    times_low: float | None
    times_high: float | None
    times_computed: str


def _times(times: int | RolledNumber | None) -> _Times:
    """A loop's count as the model's fields: a number, a range, or the code."""
    if isinstance(times, int) and not isinstance(times, bool):
        return {"times": times}
    if isinstance(times, RolledNumber) and times.random is not None:
        return {"times_low": times.low, "times_high": times.high}
    if isinstance(times, RolledNumber) and times.computed is not None:
        return {"times_computed": times.computed}
    return {}
