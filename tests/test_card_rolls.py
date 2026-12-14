"""A card's chance in words where a Worship trial or a trap rolls it."""

from __future__ import annotations

from collections.abc import Callable

from conftest import MakesBuild

from idleonwikibot.core.wiki.card_rolls import rolls_in_words
from idleonwikibot.models.cards.card_roll import CardRoll
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.cards.card_chance_repo import CardChanceRepo
from idleonwikibot.repos.cards.card_roll_repo import CardRollRepo
from idleonwikibot.views.card_rolls import PlacedRoll, card_rolls

SOUL_PLACE, CLAIM_PLACE = "ActorEvents_340._event_4", "ActorEvents_340._customEvent_TrapStuff"
TRAP = {"per_hour": 3600.0, "times": 4.0, "power": 0.62, "percent": 100.0}


def _loader(tmp_build: MakesBuild, souls: dict[str, list[dict[str, float]]]) -> Loader:
    facts = {"card_soul_chances": {"groups": souls},
             "card_trap_chances": {"groups": {"A.one": [TRAP], "B.two": [TRAP, TRAP]}}}
    return Loader.for_version(tmp_build(_customblocks=facts))


def _rolls(loader: Loader, kind: str) -> list[PlacedRoll]:
    """The rolls ``kind``'s cards show, as `card_rolls` places them for a card of that source."""
    return [PlacedRoll(one, "") for one in loader.get(CardRollRepo).of_kind(kind)]


def test_one_rate_is_written_without_its_place(tmp_build: MakesBuild) -> None:
    loader = _loader(tmp_build, {SOUL_PLACE: [{"chance": 0.07}], CLAIM_PLACE: [{"chance": 0.07}, {"chance": 0.07}]})
    assert rolls_in_words(_rolls(loader, "Worship")) == "0.07 * Card drop multiplier"
    assert rolls_in_words(_rolls(loader, "Trapping")) == "pow(Seconds the trap was set / 3600 * 4, 0.62) * Card drop multiplier / 100"


def test_rates_told_apart_carry_their_places_words() -> None:
    rolls = [PlacedRoll(CardRoll(kind="Worship", group="a", chance=0.07), "as one"),
             PlacedRoll(CardRoll(kind="Worship", group="b", chance=0.05), "as two")]
    assert rolls_in_words(rolls) == "0.07 * Card drop multiplier as one; 0.05 * Card drop multiplier as two"


def test_every_card_with_no_stated_chance_reads_its_rolls(newest: Callable[[], Version]) -> None:
    """A card whose source states no chance shows its rolls, each told apart by its place's words: a place
    the newest build rolls at with no words, or words for a place it lacks, refuses here."""
    loader = Loader.for_version(newest())
    for item, chance in loader.get(CardChanceRepo).items():
        rolls = card_rolls(loader, item)
        assert chance.chance is None or not rolls
        assert len(rolls) < 2 or all(one.words for one in rolls)
