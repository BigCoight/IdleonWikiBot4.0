"""``Module:Colosseum/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.colosseum import Colosseum


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(Colosseum) == 1


def _tables(version: Version) -> dict[str, Any]:
    tables: dict[str, Any] = json.loads(Colosseum(Source.for_version(version), "1.22").page().text)["_tables"]
    return tables


def test_the_waves_add_a_monsters_groups_and_end_on_the_total(extracted: Callable[[str], Version]) -> None:
    waves = _tables(extracted("1.22"))["waves"]["rows"]
    counts = {name: sum(1 for one in waves if one["name"] == name and one["wave"] != "Total")
              for name in ("Dewdrop", "Molten", "Whimsical")}
    assert counts == {"Dewdrop": 15, "Molten": 25, "Whimsical": 50}
    # Molten's first wave is two groups of Suggma, 8 and 14, drawn once as 22.
    molten = [one for one in waves if one["name"] == "Molten"]
    assert [(one["enemy"], one["count"]) for one in molten[0]["e1"]] == [("Suggma", 22)]
    assert molten[-1]["wave"] == "Total" and molten[-1]["e1"][0]["total_file"] == "Molten_Colosseum.png"


def test_the_chests_are_ordered_by_score(extracted: Callable[[str], Version]) -> None:
    chests = [one for one in _tables(extracted("1.22"))["thresholds"]["rows"] if one["name"] == "Astro"]
    assert len(chests) == 8
    assert [one["score"] for one in chests] == sorted(one["score"] for one in chests)
