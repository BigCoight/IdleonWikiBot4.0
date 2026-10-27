"""Dungeons' loose constants: ranks, equipment families, and the book gates."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class DungeonRules(Model):
    """Dungeons' loose constants: ranks, equipment families, and the book gates.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: The credits each dungeon rank needs, drawn as the rank's progress.
    credits_per_rank: list[float]
    #: The dungeon equipment families. The first four are weapons, chosen by the character's class type (beginner, warrior, archer, mage).
    equipment_families: list[str]
    #: The talents whose max level gates the Flurbo shop's books: book `n` from the sixth needs talent `book_talents[n - 5]` at `60 + 10 * (n - 4)`.
    book_talents: list[int]

    def render(self) -> str:
        return "DungeonRules"
