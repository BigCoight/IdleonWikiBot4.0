"""The Chip Repository's weekly roll, read from the game, and the rows its module draws."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world4.lab_rotation import LAB_ROTATION
from idleonwikibot.models.world4.lab_rotation import LabRotation as Rule
from idleonwikibot.repos.published import published
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.lab_rotation import LabRotation, swapped

RULE = Rule(
    week_seconds=604800, roll_scale=1000, slot_seeds=[0, 500, 1000], chip_one_short=10, slot_step=500,
    reroll_step=765, reroll_attempts=100, always_from=21, always_to=23, bling_from=18, bling_to=20, bling=37,
    swap_by=10, swap_least=1,
)


@pytest.fixture(scope="module")
def build(cut: Callable[..., Version]) -> Source:
    return Source.for_version(cut())


def test_the_roll_is_read_from_the_lab_screen(build: Source) -> None:
    assert build.repo(published(LAB_ROTATION)).row() == RULE


def test_the_first_range_always_swaps_and_the_second_only_without_bling() -> None:
    assert swapped(RULE, 17) is None
    assert swapped(RULE, 18) == (8, "withoutBling")
    assert swapped(RULE, 20) == (10, "withoutBling")
    assert swapped(RULE, 21) == (11, "always")
    assert swapped(RULE, 23) == (13, "always")
    assert swapped(RULE, 24) is None


def test_chip_one_draws_all_but_the_last_ten_and_only_chip_two_reaches_the_swaps(build: Source) -> None:
    chips = LabRotation(build, build.version.version).chip_rows()
    assert len(chips) == 22
    assert [one["index"] for one in chips if one["slots"] == [1, 2]] == list(range(12))
    swaps = {one["name"]: (one["swap"], one["swapWhen"]) for one in chips if "swap" in one}
    assert swaps == {"Silkrode Processor": (8, "withoutBling"), "Poker Chip": (9, "withoutBling"),
                     "Omega Nanochip": (10, "withoutBling"), "Omega Motherboard": (11, "always")}


def test_the_tesseract_jewels_are_never_sold_and_the_bling_text_names_jewels_only(build: Source) -> None:
    subject = LabRotation(build, build.version.version)
    jewels = {one["name"]: one.get("swapWhen") for one in subject.jewel_rows()}
    assert [name for name, when in jewels.items() if when == "always"] == [
        "Deadly Wrath Jewel", "North Winds Jewel", "Eternal Energy Jewel"]
    values = subject.roll_values()
    assert values["bling"] == "Laboratory Bling"
    assert "Jewels" in values["blingText"] and "chip" not in values["blingText"].lower()
    assert "Poker Chip" in values["blingNote"]
