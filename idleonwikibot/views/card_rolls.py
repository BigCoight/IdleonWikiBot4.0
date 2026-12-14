"""The card rolls a card's chance shows where the game rolls it on the player's own play: a Worship trial's
soul card, a trap's critter card (`CardRollRepo`), each with its place's words where it must be told apart.

A card shows these where no source states its chance (`CardChanceRepo`): each distinct roll its source's
kind makes. Where there are several, each carries its place's words from ``wiki/card_roll_places.toml``; a
place told apart with no words, or words for a place the build rolls at nowhere, refuses.
"""

from __future__ import annotations

from typing import NamedTuple

from idleonwikibot.models.cards.card_roll import CardRoll
from idleonwikibot.models.overrides.wiki.card_roll_places import CardRollPlacesFile
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos.cards.card_chance_repo import CardChanceRepo
from idleonwikibot.repos.cards.card_roll_repo import CardRollRepo


class PlacedRoll(NamedTuple):
    """A roll and its place's words; empty where the card rolls at one rate."""

    roll: CardRoll
    words: str


def _places(groups: set[str]) -> dict[str, str]:
    """``card_roll_places``'s words by place.

    Raises:
        LookupError: A line names a place the build rolls at nowhere.
    """
    places = {one.group: one.words for one in override_file(CardRollPlacesFile).place}
    if stale := sorted(set(places) - groups):
        raise LookupError(f"card_roll_places names {', '.join(stale)}, where this build rolls no card")
    return places


def card_rolls(loader: Loader, item: str) -> list[PlacedRoll]:
    """Card ``item``'s rolls, where no source states its chance and its source's kind rolls it; else none.

    Raises:
        LookupError: A place told apart from another has no words, or a line names no place.
    """
    chance = loader.get(CardChanceRepo).get(item)
    if chance is None or chance.chance is not None or not chance.kind:
        return []
    repo = loader.get(CardRollRepo)
    rolls = repo.of_kind(chance.kind)
    if len(rolls) < 2:
        return [PlacedRoll(one, "") for one in rolls]
    places = _places({one.group for _key, one in repo.items()})
    if unworded := [one.group for one in rolls if one.group not in places]:
        raise LookupError(f"{chance.kind} cards roll at {len(rolls)} rates; card_roll_places has no words for {', '.join(unworded)}")
    return [PlacedRoll(one, places[one.group]) for one in rolls]
