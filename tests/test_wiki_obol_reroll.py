"""The obol altar's reroll chances by shape, read from the game's code, on build 1.22."""

from __future__ import annotations

import json
import math
from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import obols
from idleonwikibot.repos.version import Version


def test_reroll_chances_by_shape(extracted: Callable[[str], Version]) -> None:
    reroll = json.loads(obols.obols_data(Source.for_version(extracted("1.22")), "1.22").text)["reroll"]
    assert reroll["rolls"] == 2 and reroll["shapes"] == ["Circle", "Square", "Hexagon", "Sparkle"]
    rows = {row["stat"]: row for row in reroll["rows"]}
    # Circle and Square skip Weapon Power, so Str is its draw alone: 1 in 5.
    assert rows["Weapon Power"]["chances"]["Circle"] == 0
    assert math.isclose(rows["Weapon Power"]["chances"]["Hexagon"], 1 / 11)
    assert math.isclose(rows["Str"]["chances"]["Circle"], 1 / 5)
    assert math.isclose(rows["Str"]["chances"]["Hexagon"], 10 / 11 / 5)
    # The top of a stat roll is 1 + the obol's tier (ID, from 0 at Bronze).
    assert rows["Str"]["highCurve"] == {"kind": "add", "per": 1, "base": 1, "counter": "tier"}
    assert rows["Weapon Power"]["high"] == "1"
    # What falls through: all of it to an obol's one misc bonus.
    assert math.isclose(rows["Misc (an obol with one misc bonus)"]["chances"]["Circle"], 4 / 15)
