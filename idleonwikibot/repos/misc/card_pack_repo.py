"""What each card pack rolls."""

from __future__ import annotations

from idleonwikibot.models.misc.card_pack_outcome import CardPackOutcome
from idleonwikibot.models.misc.roll_outcome import outcome_fields
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the packs under.
FACT = "card_packs"


class CardPackRepo(Repository[CardPackOutcome]):
    """`_customblocks.card_packs`, one row per outcome of a pass, keyed ``pack:index``.

    A pack the inventory opens through an event-box function is in
    `EventBoxRepo` under its own item id.
    """

    sections = (FACTS,)
    category = "Cards"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for pack in found["packs"]:
            for index, leaf in enumerate(pack["outcomes"]):
                try:
                    outcome = CardPackOutcome.model_validate(
                        {
                            "index": index,
                            "pack": pack["pack"],
                            "passes": pack["passes"],
                            **outcome_fields(leaf),
                        }
                    )
                except ValueError as error:
                    self.version.problem(f"{FACT} {pack['pack']} {index}: {error}")
                    continue
                self.add(f"{pack['pack']}:{index}", outcome)
