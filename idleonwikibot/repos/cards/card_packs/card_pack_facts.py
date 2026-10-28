"""What each card pack rolls."""

from __future__ import annotations

from idleonwikibot.facts._core.roll_leaf import outcome_fields
from idleonwikibot.facts.cards.card_packs.card_packs import CARD_PACKS
from idleonwikibot.models.cards.card_packs.card_pack_outcome import CardPackOutcome
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CardPackFacts(Repository[CardPackOutcome]):
    """`_customblocks.card_packs`, one row per outcome of a pass, keyed ``pack:index``.

    A pack the inventory opens through an event-box function is in
    `EventBoxFacts` under its own item id.
    """
    place = Place("Card Packs")

    def build(self) -> None:
        found = self.fact(CARD_PACKS)
        if found is None:
            return
        for pack in found.packs:
            for index, leaf in enumerate(pack.outcomes):
                try:
                    outcome = CardPackOutcome.model_validate(
                        {
                            "index": index,
                            "pack": pack.pack,
                            "passes": pack.passes,
                            **outcome_fields(leaf),
                        }
                    )
                except ValueError as error:
                    self.version.problem(f"{CARD_PACKS.name} {pack.pack} {index}: {error}")
                    continue
                self.add(f"{pack.pack}:{index}", outcome)
