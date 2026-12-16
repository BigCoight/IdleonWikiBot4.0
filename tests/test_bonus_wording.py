"""A bonus row a list would draw wrong is listed, the wiki's words stand where the game's are none, and a
superbit's words stop where its screen fills the save's total."""

from __future__ import annotations

import tomllib
from collections import Counter
from collections.abc import Callable, Mapping
from pathlib import Path

from idleonwikibot.core.extract.game_values import JsonLike, is_entry
from idleonwikibot.core.wiki.bonus_wording import unwritten, unwritten_by_system
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.models.world_5.gaming.gaming_superbits.gaming_superbits import (
    GamingSuperbit,
)
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.all_systems.bonuses import Bonuses
from idleonwikibot.views.plumbing.bonus_index.bonus_wordings import (
    BonusWording,
    BonusWordings,
)

#: The rows not yet written, per system and kind; each count only falls.
UNWRITTEN: dict[str, dict[str, int]] = tomllib.loads((Path(__file__).parent / "bonus_text_cases.toml").read_text(encoding="utf-8"))


def test_a_row_with_no_text_or_an_unfilled_mark_is_listed(newest: Callable[[], Version]) -> None:
    version = newest()
    source = Source.for_version(version)
    held = Bonuses(source, version.version).payload().get("bonuses")
    rows: list[Mapping[str, JsonLike]] = [one for one in held.values() if is_entry(one)] if is_entry(held) else []
    found = unwritten_by_system(rows)
    over = [f"{system}: {kind} {count} (listed {UNWRITTEN.get(system, {}).get(kind, 0)})"
            for system, kinds in found.items() for kind, count in kinds.items()
            if count != UNWRITTEN.get(system, {}).get(kind, 0)]
    loose = [f"{system}: {kind} listed, none found" for system, kinds in UNWRITTEN.items() for kind in kinds
             if not found.get(system, Counter()).get(kind)]
    assert not over + loose, "write these rows, or lower the listed counts:\n" + "\n".join(over + loose)
    # Each [[wording]] entry names one row of the newest build.
    assert len(source.repo(BonusWordings).as_list) == len(override_file(BonusSystemsFile).wording)


def test_a_mark_is_filled_by_its_field() -> None:
    assert unwritten({"text": ""}) == "no text"
    assert unwritten({"text": "+{% Damage"}) == "unfilled"
    assert unwritten({"text": "+{% Damage", "curve": {"kind": "add", "per": 1}}) is None
    assert unwritten({"text": "}x Luck", "fixed": 2}) is None


def test_the_wikis_words_stand_where_the_game_has_none_and_name_its_count() -> None:
    worded = BonusWording(text="+{% Damage", counter="high score")
    assert worded.words("") == "+{% Damage"
    assert worded.words("x{ Bits ]") == "x{ Bits (high score)"


def test_a_superbits_words_stop_where_its_screen_fills_the_total() -> None:
    bit = GamingSuperbit(description="", cost_mantissa=1, cost_exponent=1, name="Bits per Achievement")
    assert bit.bonus_face(None, "x1.03 Bits per Achievement (}). Total bonus: x{").text == "x1.03 Bits per Achievement"
    assert bit.bonus_face(None, "+1% Speed per Lv.   Total Bonus: +{% Spd").text == "+1% Speed per Lv."
