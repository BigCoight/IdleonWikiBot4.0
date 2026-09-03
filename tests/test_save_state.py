"""Reading a cloud save back onto the engine's attributes.

The fixtures here are hand-written key tables and hand-written save fragments,
not the real files: a test that asserted on the real account's numbers would
change whenever somebody plays the game. Three tests at the foot do read
the committed saves, because the shapes they pin -- a JSON-encoded container, an
attribute split across two keys -- are only real in a real file.
"""

from __future__ import annotations

import datetime as dt
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot import paths
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.save import dating
from idleonwikibot.core.save.state import SaveState, load_save
from idleonwikibot.repos.version import Version

SAVES = ["latest", "live-game-2026-01-11", "live-game-2025-10-26", "live-game-2025-08-23"]


def entry(
    key: str,
    attribute: str,
    path: str = "",
    kind: str = "addSaveEntryList",
    suffix: str = "",
) -> dict[str, Any]:
    return {
        "key": key,
        "attribute": attribute,
        "path": path,
        "kind": kind,
        "suffix": suffix,
    }


def test_a_literal_key_is_the_whole_attribute() -> None:
    state = SaveState({"OptLacc": [4, 5, 6]}, [entry("OptLacc", "OptionsListAccount")])
    assert state.read("OptionsListAccount", (1,)) == 5


def test_a_json_encoded_container_is_decoded_before_it_is_indexed() -> None:
    # `Tower` arrives as a string. Indexing it without decoding returns
    # characters of JSON, which look like values and are not -- the shape trap
    # this loader exists to avoid.
    state = SaveState(
        {"Tower": json.dumps([11, 201, 51])},
        [entry("Tower", "TowerInfo", kind="addSaveEntryJsonList")],
    )
    assert state.read("TowerInfo", (1,)) == 201


def test_an_attribute_split_across_two_keys_is_read_from_the_right_one() -> None:
    # `Cards[0]` and `[1]` are account-wide keys; `[2]` and `[3]` are written
    # once per character. A loader that picks one source and stops answers half
    # the attribute with None.
    state = SaveState(
        {"Cards0": '{"a":1}', "CardEquip_0": [7, 8]},
        [
            entry("Cards0", "Cards", "[0]", "addSaveEntryMap"),
            entry("CardEquip", "Cards", "[2]", suffix="character"),
        ],
    )
    assert state.read("Cards", (2, 1)) == 8
    assert [one.steps for one in state.account["Cards"]] == [(0,)]


def test_a_member_expanded_key_puts_the_member_in_the_path() -> None:
    # `FamVal` + `MinigameHiscores` is one member of `FamilyValuesMap`, not a
    # key called `FamValMinigameHiscores`.
    state = SaveState(
        {"FamValMinigameHiscores": [3, 4]},
        [entry("FamVal", "FamilyValuesMap", '[""+r]', suffix="index")],
    )
    fragments = state.account["FamilyValuesMap"]
    assert [one.steps for one in fragments] == [("MinigameHiscores",)]


def test_a_prefix_that_takes_both_a_member_and_a_character_takes_both() -> None:
    # `PVStatList_3` is character 3's `PersonalValuesMap.StatList`. Reading the
    # trailing number as part of the member name invents a member; ignoring it
    # puts every character's values on character 0.
    state = SaveState(
        {"PVStatList_3": [1, 2]},
        [entry("PV", "PersonalValuesMap", '[""+r]', suffix="character")],
    )
    assert list(state.characters["PersonalValuesMap"]) == [3]
    assert state.characters["PersonalValuesMap"][3][0].steps == ("StatList",)


def test_an_appended_number_can_be_an_index_rather_than_a_character() -> None:
    # `CauldronJobs0` puts the 0 into the attribute's own path, because the
    # serialiser wrote `CauldronJobs[r]`. `OptL_0` puts it on the character,
    # because that serialiser wrote the whole attribute. Both end in a number.
    state = SaveState(
        {"CauldronJobs0": "[1]", "OptL_0": [9]},
        [
            entry("CauldronJobs", "CauldronJobs", "[r]", "addSaveEntryJsonList", "index"),
            entry("OptL", "OptionsList", suffix="character"),
        ],
    )
    assert [one.steps for one in state.account["CauldronJobs"]] == [(0,)]
    assert state.characters["OptionsList"][0][0].steps == ()


def test_the_longest_prefix_claims_a_key() -> None:
    # `PV` and `PVt` are both prefixes of `PVtStarSign_3`. Letting the short one
    # win invents a `PersonalValuesMap` member called `tStarSign`.
    state = SaveState(
        {"PVtStarSign_3": "Fatty Doodoo"},
        [
            entry("PV", "PersonalValuesMap", '[""+r]', suffix="character"),
            entry("PVt", "PersonalValuesMap", '[""+r]', "addSaveEntryString", "character"),
        ],
    )
    assert state.characters["PersonalValuesMap"][3][0].steps == ("StarSign",)


def test_a_slot_that_cannot_be_read_says_which_of_four_reasons() -> None:
    # Counting these together would hide the one that matters: an index past the
    # end is content this account has not reached, and a missing attribute is a
    # slot no save can ever speak to.
    state = SaveState({"OptLacc": [1, 2]}, [entry("OptLacc", "OptionsListAccount")])
    assert state.reach("OptionsListAccount", (5,)).why == "index past the end of the list"
    assert state.reach("Nothing", (0,)).why == "no such attribute in this save"
    assert state.reach("OptionsListAccount", (0, 3)).why == "not indexable: int"


def test_a_serialiser_that_writes_json_and_did_not_is_a_failure_not_a_shrug() -> None:
    with pytest.raises(ValueError, match="not JSON"):
        SaveState({"Tower": "not json"}, [entry("Tower", "TowerInfo", kind="addSaveEntryJsonList")])


def test_a_save_is_dated_by_its_own_clock_and_not_by_its_filename() -> None:
    # Two of the four committed saves are named for a different day than they
    # were taken on, which is why nothing reads the filename.
    raw = json.loads(
        (paths.SAVES_ROOT / "live-game-2025-08-23.json").read_text(encoding="utf-8")
    )
    when = dating.taken_at(raw)
    assert when is not None
    assert when.date() == dt.date(2025, 8, 30)


def test_every_committed_save_names_the_version_its_server_was_serving() -> None:
    served = {}
    for name in SAVES:
        raw = json.loads((paths.SAVES_ROOT / f"{name}.json").read_text(encoding="utf-8"))
        served[name] = dating.served_version(raw)
    assert served == {
        "latest": 136,
        "live-game-2026-01-11": 119,
        "live-game-2025-10-26": 111,
        "live-game-2025-08-23": 111,
    }


@pytest.mark.slow
def test_the_installed_build_states_which_versions_it_will_run_against() -> None:
    # The pairing rests on this. If it ever returns nothing, the idiom moved and
    # every claim about which build a save belongs to is unfounded rather than
    # merely unproven.
    try:
        source = load_bundle()
    except (GameNotFound, OSError):  # pragma: no cover
        pytest.skip("game bundle not available")
    accepted = dating.accepted_versions(parse(source.data))
    assert len(accepted) == 2
    assert dating.MAINTENANCE not in accepted


def test_the_newest_save_is_read_almost_whole_by_the_games_own_key_table(
    extracted: Callable[..., Version],
) -> None:
    # 775 of 797. The 22 left over are the `CharSAVED_n` marker, which the game
    # writes as a bare 5 with no attribute behind it, and eleven keys the server
    # writes and the bundle never mentions.
    state = load_save(
        Path(paths.SAVES_ROOT / "latest.json"), extracted("1.20d")
    )
    assert len(state.raw) - len(state.unplaced) >= 770
    assert state.character_count == 11
    assert "servervars" in state.unplaced
