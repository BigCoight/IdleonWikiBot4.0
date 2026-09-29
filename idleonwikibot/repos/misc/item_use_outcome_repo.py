"""What an item hands out when its use rolls."""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.models.misc.item_use_outcome import ItemUseOutcome
from idleonwikibot.models.misc.roll_outcome import outcome_fields
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo

#: The record the facts pass writes the uses under.
FACT = "item_uses"

#: A computed item that is a random pick from one `RANDOlist` entry. Matched
#: against the code fact's own text of the expression, not the bundle.
FROM_RANDO = re.compile(r"RANDOlist\[(\d+)\]")


class ItemUseOutcomeRepo(Repository[ItemUseOutcome]):
    """`_customblocks.item_uses`, one row per outcome, keyed ``item:index``.

    An outcome whose item is picked from a `RANDOlist` entry carries that
    entry's items as its pool: `GemP19` gives one of `RANDOlist[77]`'s boss
    obols.
    """

    sections = (FACTS,)
    category = "Events"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for use in found["items"]:
            for index, leaf in enumerate(use["outcomes"]):
                try:
                    outcome = ItemUseOutcome.model_validate(
                        {
                            "index": index,
                            "used": use["item"],
                            "account_slot": leaf.get("slot"),
                            **_times(leaf.get("times")),
                            **outcome_fields(leaf),
                            "item_pool": self._pool(leaf.get("item")),
                        }
                    )
                except ValueError as error:
                    self.version.problem(f"{FACT} {use['item']} {index}: {error}")
                    continue
                self.add(f"{use['item']}:{index}", outcome)


    def _pool(self, item: Any) -> list[str]:
        """The items a pick from one `RANDOlist` entry chooses among, if it is one."""
        if not isinstance(item, dict) or "computed" not in item:
            return []
        entries = set(FROM_RANDO.findall(str(item["computed"])))
        if len(entries) != 1:
            return []
        index = int(entries.pop())
        if not self.version.has_section(RandoListRepo.sections[0]):
            return []
        rando = RandoListRepo.load(self.version)
        if index >= len(rando):
            self.version.problem(f"{FACT}: RANDOlist has no entry {index}")
            return []
        return list(rando.at(index).elements)


def _times(times: Any) -> dict[str, Any]:
    """A loop's count as the model's fields: a number, a range, or the code."""
    if isinstance(times, (int, float)) and not isinstance(times, bool):
        return {"times": times}
    if isinstance(times, dict) and "random" in times:
        return {"times_low": times["low"], "times_high": times["high"]}
    if isinstance(times, dict) and "computed" in times:
        return {"times_computed": times["computed"]}
    return {}
