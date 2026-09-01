"""Which maps changed between two builds, and what is said about each."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.tools.scenes.map_diff import differences


def one_map(**fields: Any) -> dict[str, Any]:
    """A map row with only what a test cares about set."""
    return {"name": "GrasslandaTown", "width": 960, "height": 544, **fields}


def test_a_map_nothing_touched_says_nothing() -> None:
    assert differences(one_map(), one_map()) == []


def test_an_actor_that_moved_says_what_moved() -> None:
    was = one_map(actors=[{"name": "NPCs 18", "x": 273}])
    now = one_map(actors=[{"name": "NPCs 18", "x": 254}])
    assert differences(was, now) == [
        "1 actor(s) changed:",
        "  NPCs 18: x 273 -> 254",
    ]


def test_an_actor_is_named_by_the_picture_it_shows() -> None:
    # `NPCs 18` says which instance and nothing about what it is.
    was = one_map(actors=[{"name": "NPCs 18", "x": 1, "animationFromCode": ["Bort"]}])
    now = one_map(actors=[{"name": "NPCs 18", "x": 2, "animationFromCode": ["Bort"]}])
    assert differences(was, now)[1] == "  NPCs 18 (Bort): x 1 -> 2"


def test_an_actor_that_became_something_else_says_both() -> None:
    # Between 1.20a and 1.20d a chest on `GrasslandaTown` became an event card
    # and one NPC became another. A line saying only that the actor changed
    # hides the most interesting thing about it.
    was = one_map(actors=[{"name": "NPCs 18", "animationFromCode": ["Coastiolyte"]}])
    now = one_map(actors=[{"name": "NPCs 18", "animationFromCode": ["Bort"]}])
    assert differences(was, now)[1] == "  NPCs 18 (Coastiolyte -> Bort)"


def test_a_map_full_of_changes_stops_naming_them() -> None:
    was = one_map(actors=[{"name": f"NPCs {n}", "x": 0} for n in range(12)])
    now = one_map(actors=[{"name": f"NPCs {n}", "x": 1} for n in range(12)])
    said = differences(was, now)
    assert said[0] == "12 actor(s) changed:"
    assert said[-1] == "  and 4 more"


def test_an_actor_that_arrived_is_counted_apart_from_one_that_moved() -> None:
    was = one_map(actors=[{"name": "NPCs 18", "x": 1}])
    now = one_map(actors=[{"name": "NPCs 18", "x": 1}, {"name": "NPCs 19", "x": 2}])
    assert differences(was, now) == ["1 actor(s) added: NPCs 19"]


def test_the_ground_and_the_backdrop_are_reported_by_name() -> None:
    was = one_map(platformFromCode=13, backgroundFromCode=6)
    now = one_map(platformFromCode=14, backgroundFromCode=6)
    assert differences(was, now) == ["ground 13 -> 14"]


def test_a_portal_the_code_makes_is_counted() -> None:
    was = one_map(createdFromCode=[{"typeId": 47}])
    now = one_map(createdFromCode=[{"typeId": 47}, {"typeId": 47}])
    assert differences(was, now) == ["actors the code makes 1 -> 2"]


def test_a_change_that_draws_nothing_is_still_named() -> None:
    # `xSpaceaaTown` differs between 1.20a and 1.20d only in four behaviour
    # settings that went from null to an empty list. The two pictures are
    # identical, and a reader looking at them has to be told that is the answer.
    was = one_map(behaviours=[{"id": 23, "properties": None}])
    now = one_map(behaviours=[{"id": 23, "properties": []}])
    assert differences(was, now) == ["nothing that is drawn: behaviours differ"]
