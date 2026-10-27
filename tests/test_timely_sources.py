"""Time-limited sources: the event prizes history, and what each source gives."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.store import history
from idleonwikibot.models.events.event_box_table import (
    BoxAmount,
    BoxMilestone,
    BoxOverride,
    BoxRow,
    EventBoxTable,
)
from idleonwikibot.repos.items.timely_source_repo import _given, _paid


def prizes(boxes: list[dict[str, object]], tiers: list[dict[str, object]]) -> dict[str, object]:
    return {"boxes": boxes, "minigame": tiers}


COOLER = {"box": "Quest49", "rows": [{"items": ["PremiumGem"], "chance": 0.5}]}
OYSTER = {"box": "Quest50", "rows": [{"items": ["Pearl4"], "chance": 0.05}]}
OYSTER_LATER = {"box": "Quest50", "spawns": [{"monster": "crabcakeB", "chance": 0.5}]}
WHEEL = [{"tier": 0, "chance": 0.1, "items": [{"item": "Quest88", "quantity": 1}]}]


def test_an_unchanged_box_is_written_once(tmp_path: Path) -> None:
    # A box that holds between two builds is written as the same; one that
    # changed is written whole, and reading gives every record its value back.
    path = tmp_path / history.EVENT_PRIZES[0]
    records = [
        {"build": "a", "sha256": "a", "prizes": prizes([COOLER, OYSTER], WHEEL)},
        {"build": "b", "sha256": "b", "prizes": prizes([COOLER, OYSTER_LATER], WHEEL)},
        {"build": "c", "sha256": "c", "prizes": prizes([COOLER, OYSTER_LATER], [])},
    ]
    history.write(path, records)
    raw = json.loads(path.read_text(encoding="utf-8"))["builds"]
    assert raw[1]["prizes"]["boxes"] == [{"box": "Quest49", "same": True}, OYSTER_LATER]
    assert raw[1]["prizes"]["minigame"] == {"same": True}
    assert raw[2]["prizes"]["minigame"] == []
    assert [one["prizes"] for one in history.read(path)] == [one["prizes"] for one in records]


def test_a_box_gives_each_item_once_with_its_rows_chance() -> None:
    table = EventBoxTable(
        box="Quest109",
        milestones=[BoxMilestone(items=["EquipmentNametag9"], amount=BoxAmount(quantity=1), start=400)],
        rows=[
            BoxRow(items=["PremiumGem"], chance=0.6, amount=BoxAmount(quantity=1)),
            # A family is shared among its members.
            BoxRow(items=["CardsY1", "CardsY2"], chance=0.2, amount=BoxAmount(low=1, high=3)),
        ],
        override=BoxOverride(item="Quest91", one_in=100),
    )
    assert _given(table) == [
        ("PremiumGem", 0.6, 1.0),
        ("CardsY1", 0.1, None),
        ("CardsY2", 0.1, None),
        ("EquipmentNametag9", None, 1.0),
        ("Quest91", None, None),
    ]


def test_a_minigame_pays_each_item_at_its_tiers_chance() -> None:
    assert _paid(WHEEL) == [("Quest88", 0.1, 1.0)]
