"""The card sets."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.cards.card_sets.card_set import CardSet
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import card_sets
from idleonwikibot.repos._core.places import Place


class CardSetRepo(Repository[CardSet]):
    """`CardSets`, keyed by the set's name.

    Fifteen rows for thirteen named sets: the game keeps two spare. Those two
    stay in the ordered view, where the position is what `CardRepo` counts
    through, and out of the keyed one.
    """

    set_rows = Section(Texts, "CardSets")
    place = Place("Card Sets")

    def build(self) -> None:
        names = card_sets()
        rows = self.set_rows
        if len(names) > len(rows):
            self.version.problem(
                f"item_tables' card_sets names {len(names)} sets and CardSets holds {len(rows)}"
            )
        for index, row in rows.items():
            try:
                entry = CardSet.from_row(
                    row.values, name=names[index] if index < len(names) else f"Set {index}"
                )
            except ValueError as error:
                self.version.problem(f"CardSets row {index}: {error}")
                continue
            if index >= len(names):
                # The game pads the list with blank sets (no bonus, Blank.png); a set
                # past the names that carries a bonus is one the names must add.
                if str(entry.bonus).strip():
                    self.version.problem(
                        f"CardSets row {index} carries a bonus ({entry.bonus}) and item_tables' "
                        f"card_sets names only {len(names)} sets"
                    )
                self.append(entry)
                continue
            self.add(str(entry.name), entry)
