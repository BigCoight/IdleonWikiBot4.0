"""What an item hands out when its use rolls."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.item_use_outcome import ItemUseOutcome
from idleonwikibot.models.misc.roll_outcome import outcome_fields
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the uses under.
FACT = "item_uses"


class ItemUseOutcomeRepo(Repository[ItemUseOutcome]):
    """`_customblocks.item_uses`, one row per outcome, keyed ``item:index``."""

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
                        }
                    )
                except ValueError as error:
                    self.version.problem(f"{FACT} {use['item']} {index}: {error}")
                    continue
                self.add(f"{use['item']}:{index}", outcome)


def _times(times: Any) -> dict[str, Any]:
    """A loop's count as the model's fields: a number, a range, or the code."""
    if isinstance(times, (int, float)) and not isinstance(times, bool):
        return {"times": times}
    if isinstance(times, dict) and "random" in times:
        return {"times_low": times["low"], "times_high": times["high"]}
    if isinstance(times, dict) and "computed" in times:
        return {"times_computed": times["computed"]}
    return {}
