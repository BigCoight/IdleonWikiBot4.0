"""The card sets."""

from __future__ import annotations

from idleonwikibot.models.misc.card_set import CardSet
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import card_sets


class CardSetRepo(Repository[CardSet]):
    """`CardSets`, keyed by the set's name.

    Fifteen rows for thirteen named sets: the game keeps two spare. Those two
    stay in the ordered view, where the position is what `CardRepo` counts
    through, and out of the keyed one.
    """

    sections = ("CardSets",)
    category = "Cards"

    def build(self) -> None:
        names = card_sets()
        for index, row in enumerate(self.section()):
            try:
                entry = CardSet.from_row(
                    row, name=names[index] if index < len(names) else f"Set {index}"
                )
            except ValueError as error:
                self.version.problem(f"CardSets row {index}: {error}")
                continue
            if index >= len(names):
                self.append(entry)
                continue
            self.add(str(entry.name), entry)
