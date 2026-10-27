"""What `Hints` rows mean."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.hints.hint_repo import HintRepo

#: The smallest section holding row 0 of the real one, verbatim.
SECTION = [[["Hint_Intro_传", "Hints_will_tell_you_specific_details_you'd_not_realize_on_your_own!_Like_how_the_QUICK_button_in_the_bottom_left_of_shops_makes_the_plus_button_on_items_Buy_All!"]]]  # noqa: E501


def test_row_0_reads_as_labelled(tmp_path: Path) -> None:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    (directory / "Hints.json").write_text(json.dumps(SECTION), encoding="utf-8")

    rows = HintRepo.load(Version("1.00", tmp_path)).as_list

    assert len(rows) == 1
    row = rows[0]
    assert row.world == 0
    assert row.num == 0
    assert row.name.raw == "Hint_Intro_传"
    assert row.hint.raw == "Hints_will_tell_you_specific_details_you'd_not_realize_on_your_own!_Like_how_the_QUICK_button_in_the_bottom_left_of_shops_makes_the_plus_button_on_items_Buy_All!"  # noqa: E501
