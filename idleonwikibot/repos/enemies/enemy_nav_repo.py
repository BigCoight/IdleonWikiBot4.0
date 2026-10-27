"""Where each monster sits in the walk through its world."""

from __future__ import annotations

from idleonwikibot.models.cards.card import Card
from idleonwikibot.models.enemies.enemy_nav import EnemyNav
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import crystals, nav_categories
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo

#: Internal names beginning with this are the crystal variants themselves, which
#: have no crystal of their own.
CRYSTAL_PREFIX = "Crystal"


class EnemyNavRepo(Repository[EnemyNav]):
    """Previous and next monster, keyed by internal name.

    Derived, not read. The game states no order for the monsters of a world
    anywhere except the card sets, so that is what the walk follows -- which is
    also why a monster with no card is not in it, and why the resource, dungeon
    and event sets are excluded: they are collections, not places.

    The set is gathered once into a list and walked, so a gap in a set's
    numbering shifts nobody: **the neighbours are the cards either side, not the
    cards whose numbers happen to be adjacent.** Asking for the card at
    ``order +/- 1`` gets those two confused.
    """

    place = Place("Enemies")
    ts_keyed = True
    names_from = NameSource.MONSTER

    cards: CardRepo
    monsters: MonsterRepo

    def build(self) -> None:
        by_crystal = crystals()
        for category, crystal in by_crystal.items():
            if self.monsters.get(crystal) is None:
                self.version.problem(
                    f"enemy_tables names {crystal} as {category}'s crystal, and the "
                    f"build has no such monster"
                )
        for category, cards in self._sets().items():
            for position, card in enumerate(cards):
                self.add(
                    card.monster,
                    EnemyNav(
                        internal_name=card.monster,
                        prev=cards[position - 1].monster if position else None,
                        next=(
                            cards[position + 1].monster
                            if position + 1 < len(cards)
                            else None
                        ),
                        has_crystal=not card.monster.startswith(CRYSTAL_PREFIX),
                        crystal_name=by_crystal.get(category),
                        has_card=True,
                    ),
                )

    def _sets(self) -> dict[str, list[Card]]:
        """The navigable card sets, each in the order the game lists its cards.

        Cards whose monster the game does not define are left out: a card can
        outlive the monster it came from, and a walk through names nothing else
        knows about is worse than a shorter walk.
        """
        sets: dict[str, list[Card]] = {}
        for _, card in self.cards.items():
            if card.category not in nav_categories():
                continue
            if not self.monsters.contains(card.monster):
                continue
            sets.setdefault(card.category, []).append(card)
        return sets
