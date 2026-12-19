"""``Module:Events/data.json``: each edition on the build that ran it.

The expected values are the game's, quoted in the events finding's spot checks
(the build, the code site and the literal), not computed by the code under test.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.account.guild_bonuses.roll_outcome import AccountTest
from idleonwikibot.models.account.guild_bonuses.slot_comparison import SlotComparison
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.events import event_box_counts as counts
from idleonwikibot.subjects._core import editions
from idleonwikibot.subjects._core.boxes import box_table
from idleonwikibot.subjects.events import box_text
from idleonwikibot.subjects.events import page as events


def test_the_subject_is_declared_once_and_built_on_request() -> None:
    assert data_pages.declared().count(events.Events) == 1
    assert events.Events.on_request


#: A box as the data page publishes it: a milestone, where it cannot be opened,
#: a spawn with its stats, and a row whose amount depends on the count.
BOX = {
    "box": "Beach Oyster", "boxId": "Quest50",
    "milestones": [{"items": [{"id": "A", "name": "Hat"}], "quantity": 1, "from": 400, "to": 400, "once": True}],
    "notOpened": ["in the Colosseum", "in The Rift"],
    "rows": [{"items": [{"id": "B", "name": "Coin"}, {"id": "C", "name": "Gem"}], "chance": 0.5,
              "byCount": [{"counts": [{"from": 1, "to": 150}], "quantity": 2},
                          {"counts": [{"after": 150, "to": None}], "low": 3, "high": 5}]}],
    "spawns": [{"id": "frogG", "name": "Frog", "chance": 1.0}],
    "spawned": {"hp": {"add": 0, "mul": 2, "power": 1.5}, "exp": {"add": 10, "mul": 1, "power": 1}},
}


def test_a_box_states_its_lines_and_draws_its_tables() -> None:
    payload = {"currencies": [], "editions": [{"key": "Summer Break 2021", "boxes": [BOX], "uses": []}]}
    subject = events.Events(None, "1.22")  # type: ignore[arg-type]
    subject._events = payload
    assert box_text.box_lines(BOX) == [
        "The 400th {{ItemDisplay|Beach Oyster}} opened gives {{ItemDisplay|Hat}} in place of the roll, once.",
        "Can't be opened in the Colosseum or in The Rift."]
    drops = subject.drop_rows()
    # A family is a row per member, each its share; the amount by the boxes opened.
    assert [(one["name"], one["chance"]) for one in drops] == [("Coin", 0.25), ("Gem", 0.25)]
    assert [band["counts"] for band in drops[0]["bands"]] == ["1st&ndash;150th", "After the 150th"]
    assert subject.spawn_rows()[0]["spawn_line"] == (
        "The monster has floor(2 &times; level<sup>1.5</sup>) HP and gives "
        "floor({{Numdisplay|10}} + level<sup>1</sup>) EXP, the level being the opening character's.")
    # part=drops draws the lines, the rare chances and the drops, not the spawns.
    assert subject.call_for("box", "|edition=Summer Break 2021|box=Beach Oyster|part=drops") == (
        "box", "|edition=Summer Break 2021|box_id=Quest50|also=rare,drops")
    assert subject.call_for("box", "|edition=Summer Break 2021|box=Quest50|part=spawns")[0] == "spawns"


def test_every_edition_names_its_evidence_and_is_listed_once() -> None:
    found = editions.editions()
    assert [f"{one['event']} {one['year']}" for one in found] == [
        "Summer Break 2021",
        "Giftmas 2021",
        "Easter 2021",
        "Easter 2022",
        "Spring Splendor 2023",
        "iOS Release 2022",
        "Summer Break 2023",
        "Falloween 2023",
        "Anniversary 2024",
        "Summer Break 2024",
        "Giftmas 2024",
        "Valenslimes Day 2025",
        "Anniversary 2025",
        "Summer Break 2025",
        "Cropfall 2025",
        "Giftmas 2025",
        "Valenslimes Day 2026",
        "Goldrush 2026",
        "Anniversary 2026",
        "Summer Break 2026",
        "Cropfall 2026",
        "Halloween 2026",
        "Giftmas 2026",
        "Current Build 2026",
    ]


def test_every_prize_slot_the_editions_pay_has_a_name() -> None:
    assert set(editions.currencies()) == {"310", "324", "75", "74", "383"}


def on_counter(comparison: str, value: float) -> AccountTest:
    return AccountTest(slot=25, comparison=SlotComparison(comparison), value=value)


def test_a_count_band_is_whole_boxes_from_the_first() -> None:
    # `400<slot` is the 401st box on; `slot<=100` the first hundred. A band
    # starting at 0 would print "boxes 0-100".
    assert counts.of_test(on_counter(">", 400)) == [(401, None)]
    assert counts.of_test(on_counter("<=", 100)) == [(1, 101)]
    assert counts.of_test(on_counter("!=", 500)) == [(1, 500), (501, None)]


def test_contradictory_tests_leave_no_count() -> None:
    # The code nests `400<slot` inside `!(400<=slot)`; that leaf is never reached.
    assert counts.intersect(counts.of_test(on_counter(">", 400)), counts.of_test(on_counter("<", 400))) == []


def test_a_skipped_stretch_is_taken_out() -> None:
    assert counts.subtract(counts.EVERY, [(400, 1002)]) == [(1, 400), (1002, None)]


# ----------------------------------------------------------------------
# Each edition on its own build


@pytest.fixture(scope="module")
def names(cut: Callable[..., Version]) -> Source:
    return Source.for_version(cut(6))


def edition(cut: Callable[..., Version], names: Source, key: str) -> dict[str, Any]:
    entry = next(one for one in editions.editions() if f"{one['event']} {one['year']}" == key)
    built = Source.for_version(cut(entry["build"]))
    return editions._edition(entry, built, names, editions.currencies(), [])


def test_an_old_series_edition_names_its_key_and_its_own_build() -> None:
    # The builds before the renumbering live in archive-old/, which no test
    # reads; their editions are checked as entries, and drawn where extracted.
    old = {
        f"{one['event']} {one['year']}": (one["key"], one["build"])
        for one in editions.editions()
        if one["build"].startswith("0.")
    }
    assert old["Giftmas 2024"] == ("WintoOn", "0.2.25")
    assert old["Summer Break 2025"] == ("SummerFRlessgo", "0.2.40a")
    assert all(one.get("key") for one in editions.editions())


def test_cropfall_2025(cut: Callable[..., Version], names: Source) -> None:
    one = edition(cut, names, "Cropfall 2025")
    best = one["minigame"]["tiers"][0]
    assert best["chance"] == pytest.approx(0.017)
    assert best["currencies"] == [{"slot": "310", "quantity": 10}, {"slot": "324", "quantity": 10}]
    assert [item["id"] for item in best["items"]] == ["EquipmentNametag30"]
    assert [(up["name"], up["price"]) for up in one["shop"][:4]] == [
        ("Bonus Points", 20), ("Sleepy Joe Armstrong", 25), ("Coin Stacking", 15), ("Friendly Slot", 12),
    ]
    [basket] = one["boxes"]
    [milestone] = basket["milestones"]
    assert (milestone["items"][0]["id"], milestone["from"], milestone["once"]) == ("EquipmentNametag9", 400, True)


def test_giftmas_2025(cut: Callable[..., Version], names: Source) -> None:
    one = edition(cut, names, "Giftmas 2025")
    tiers = one["minigame"]["tiers"]
    assert [tier["shown"] for tier in tiers] == ["2.50%", "2.65%", "5.85%", "14.30%", "34.50%", "40.20%"]
    assert tiers[0]["ribbons"] == [15] and tiers[0]["items"][0]["id"] == "EquipmentNametag31"
    # Secret Pouch was 27 in the edition; 1.22 sells it at 30.
    assert {up["name"]: up["price"] for up in one["shop"]}["Secret Pouch"] == 27
    [gift] = one["boxes"]
    coupon = next(row for row in gift["rows"] if row["items"][0]["id"] == "GfoodcouponS")
    assert coupon["chance"] == pytest.approx(35 / 99)
    assert (coupon["low"], coupon["high"]) == (5, 50)


def test_valenslimes_day_2026(cut: Callable[..., Version], names: Source) -> None:
    one = edition(cut, names, "Valenslimes Day 2026")
    assert one["minigame"]["tiers"][0]["shown"] == "1.962%"
    assert one["minigame"]["tiers"][1]["items"][0]["id"] == "EquipmentNametag32"
    # The wiki's 200 is not the edition's price.
    assert {up["name"]: up["price"] for up in one["shop"]}["Higgs Boson"] == 150


def test_goldrush_2026(cut: Callable[..., Version], names: Source) -> None:
    one = edition(cut, names, "Goldrush 2026")
    tiers = one["minigame"]["tiers"]
    assert tiers[0]["shown"] == "1.804%"
    # The wiki's 12000 is not the game's.
    assert {"slot": "75", "quantity": 12500} in tiers[1]["currencies"]
    assert {up["name"]: up["price"] for up in one["shop"]}["Glimbo VIP Pass"] == 199


def test_anniversary_2026(cut: Callable[..., Version], names: Source) -> None:
    one = edition(cut, names, "Anniversary 2026")
    best = one["minigame"]["tiers"][0]
    assert best["shown"] == "2.037%"
    assert best["items"][0]["id"] == "EquipmentNametag36"
    assert {up["name"]: up["price"] for up in one["shop"]}["Monumental Reverence"] == 100
    assert [box["boxId"] for box in one["boxes"]] == ["Quest85"]


def test_summer_break_2026(cut: Callable[..., Version], names: Source) -> None:
    one = edition(cut, names, "Summer Break 2026")
    assert one["minigame"]["tiers"][0]["shown"] == "1.776%"
    cooler = next(box for box in one["boxes"] if box["boxId"] == "Quest49")
    # 1.19 moved the cooler's milestone from the 700th to the 500th.
    assert [milestone["from"] for milestone in cooler["milestones"]] == [500]
    [key] = one["uses"]
    assert sum(row["chance"] for row in key["rows"]) == pytest.approx(1)


def test_cropfall_2026(cut: Callable[..., Version], names: Source) -> None:
    one = edition(cut, names, "Cropfall 2026")
    best = one["minigame"]["tiers"][0]
    assert best["chance"] == pytest.approx(0.01318)
    assert best["items"][0]["id"] == "EquipmentNametag42"
    assert one["minigame"]["name"] == "Singed Cards"
    assert one["ends"] == "2026-09-21 07:00 UTC"
    assert len(one["shop"]) == 12 and one["shop"][-1]["page"] == 3


def test_a_box_folds_its_counts(cut: Callable[..., Version], names: Source) -> None:
    basket = box_table(Source.for_version(cut(6)), names, "Quest109")
    gem = next(row for row in basket["rows"] if row["items"][0]["id"] == "PremiumGem")
    assert gem["chance"] == pytest.approx(19 / 99)
    # 12-15 for the first hundred, 3-4 to the 399th, 1-2 once the 400th has
    # moved the counter past its band.
    assert [(band["counts"], band["low"], band["high"]) for band in gem["byCount"]] == [
        ([{"from": 1, "to": 100}], 12, 15),
        ([{"from": 101, "to": 399}], 3, 4),
        ([{"after": 400, "to": None}], 1, 2),
    ]
    # Every ordinary draw range sums to the whole draw.
    assert sum(row["chance"] for row in basket["rows"]) == pytest.approx(1)
