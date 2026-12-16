"""The card sets."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.cards.card_sets.card_set import CardSet
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.cards.card_repo import CardRepo


class CardSetRepo(Repository[CardSet]):
    """`CardSets`, keyed by the set's name.

    More rows than card groups: the game pads the list with spare sets. Those stay in the ordered
    view, where the position is what `CardRepo`'s groups count through, and out of the keyed one.
    """

    set_rows = Section(Texts, "CardSets")
    place = Place("Card Sets")

    cards: CardRepo

    def build(self) -> None:
        # A set's row stands at its card group's position; the group is named by its first card.
        names = self.cards.group_names
        rows = self.set_rows
        if len(names) > len(rows):
            self.version.problem(f"CardStuff holds {len(names)} card sets and CardSets holds {len(rows)}")
        for index, row in rows.items():
            try:
                entry = CardSet.from_row(
                    row.values, name=_named(names, index)
                )
            except ValueError as error:
                self.version.problem(f"CardSets row {index}: {error}")
                continue
            if index >= len(names):
                # The game pads the list with blank sets (no bonus, Blank.png); a set
                # past the names that carries a bonus is one the names must add.
                if str(entry.bonus).strip():
                    self.version.problem(
                        f"CardSets row {index} carries a bonus ({entry.bonus}) and CardStuff holds only "
                        f"{len(names)} card sets"
                    )
                self.append(entry)
                continue
            self.add(str(entry.name), entry)


def _named(names: list[str | None], index: int) -> str:
    """The set's name from its card group, or ``Set <index>`` where the group is missing or unnamed (``CardRepo``
    records an unnamed group)."""
    found = names[index] if index < len(names) else None
    return found if found is not None else f"Set {index}"
