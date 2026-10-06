"""``Module:PostOffice/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import expanded
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.post_office import PostOffice, _boxes


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(PostOffice) == 1


def test_the_page_holds_every_row_the_tables_draw(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(PostOffice(Source.for_version(extracted("1.22")), "1.22").page().text)
    tables = page["_tables"]
    streaks = expanded(tables["streaks"])[0]["streaks"]
    assert (len(streaks), len(expanded(tables["boxes"]))) == (40, 24)
    # The live page's six companies: 118 orders and 88 rewards.
    orders, rewards = expanded(tables["orders"]), expanded(tables["rewards"])
    companies = list(dict.fromkeys(one["company"] for one in orders))
    assert [sum(1 for one in orders if one["company"] == name) for name in companies] == [23, 31, 26, 8, 14, 16]
    assert [sum(1 for one in rewards if one["company"] == name) for name in companies] == [12, 15, 14, 17, 21, 9]
    # The calculator's curves, which its boxes read: add 1/0, decay 13/200 past 24.9 boxes.
    civil = _boxes(Source.for_version(extracted("1.22")))[0]
    assert [(one["curve"], one["x1"], one["x2"], one["after"]) for one in civil["bonuses"]][:2] == [
        ("add", 1, 0, 0), ("decay", 13, 200, 24.9)]
    # The table counts a bonus from the boxes past its threshold, rounded up.
    second = expanded(tables["boxes"])[0]["bonuses"][1]
    assert second["most_before"] == "From 25 boxes; at most +"
    # A column per streak, headed by it: streak 50 adds five boxes.
    assert (tables["streaks"]["columns"][1]["heads"][9], streaks[9]) == ("50", 5)


def test_an_articles_streak_calls_keep_their_columns(extracted: Callable[[str], Version]) -> None:
    office = PostOffice(Source.for_version(extracted("1.22")), "1.22")
    assert office.call_for("streaks", "|from=5|to=50") == (
        "streaks", "|columns=what," + ",".join(f"streak{at}" for at in range(1, 11)))
    assert office.call_for("streaks", "|from=55|to=100")[0] == "laterStreaks"


def test_a_shipments_calculator_box_carries_its_curves(extracted: Callable[[str], Version]) -> None:
    tables = json.loads(PostOffice(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]
    calculator = tables["calculator"]
    assert (calculator["template"], calculator["range"]) == ("Boxdata", "number")
    civil = expanded(calculator)[0]
    # The second bonus counts from 25 boxes: the threshold 24.9, rounded.
    assert (civil["form1"], civil["form2"], civil["offset2"]) == ("add", "decay", "25")
    # A shipment with no picture note still writes fileName=, empty.
    assert next(one for one in calculator["columns"] if one.get("id") == "fileName")["empty"] == ""
