"""Reopening a repository, the side lists a save edits, and the save plan.

Every plan here is computed and not written: the repositories opened are the
package's own, and a test that wrote to them would edit the tree it runs in.
"""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from idleonwikibot.core.tools.labelling import save, side_lists
from idleonwikibot.core.tools.labelling.existing import (
    apply,
    field_edits,
    open_repository,
    rename_attributes,
    repository_text,
)
from idleonwikibot.core.tools.labelling.labels import NeverShownLabel
from idleonwikibot.repos.world_5.divinity.divinity_style_repo import DivinityStyleRepo
from idleonwikibot.repos.world_5.gaming.gaming_box_repo import GamingBoxRepo
from idleonwikibot.repos.world_5.gaming.gaming_fertilizer.gaming_upgrade_repo import (
    GamingUpgradeRepo,
)


def test_a_generated_build_offers_its_key_and_a_hand_written_one_does_not() -> None:
    generated = open_repository(GamingBoxRepo)
    assert (generated.generated_build, generated.labels.key) == (True, "name")
    hand = open_repository(DivinityStyleRepo)
    assert (hand.generated_build, hand.labels.key) == (False, "")
    assert "level_required" in hand.build_source
    assert hand.other_fields == ["level_required"]


def test_an_unchanged_label_leaves_its_lines_alone() -> None:
    opened = open_repository(GamingUpgradeRepo)
    assert field_edits(opened, copy.deepcopy(opened.labels)) == []


def test_a_rename_rewrites_that_field_and_nothing_else() -> None:
    opened = open_repository(GamingUpgradeRepo)
    wanted = copy.deepcopy(opened.labels)
    wanted.columns[5].name = "text"
    wanted.columns[5].comment = "What the upgrade does."
    before = opened.model_path.read_text(encoding="utf-8").splitlines()
    after = apply("\n".join(before) + "\n", field_edits(opened, wanted)).splitlines()
    changed = [line for line in after if line not in before]
    assert changed == ["    #: What the upgrade does.", "    text: DisplayText = column(5)"]
    assert [line for line in before if line not in after] == ["    desc: DisplayText = column(5)"]


def test_the_screen_does_not_remove_an_exported_field() -> None:
    opened = open_repository(GamingUpgradeRepo)
    wanted = copy.deepcopy(opened.labels)
    wanted.columns[5].exported = False
    with pytest.raises(ValueError, match="does not remove a field"):
        field_edits(opened, wanted)


def test_a_rename_reaches_attributes_keywords_and_match_on() -> None:
    text = (
        'class A:\n    match_on = "desc"\n'
        "    def f(self, row):\n        return row.desc, B(desc=1), self.description\n"
    )
    assert rename_attributes(text, "desc", "text") == (
        'class A:\n    match_on = "text"\n'
        "    def f(self, row):\n        return row.text, B(text=1), self.description\n"
    )


def test_never_shown_is_written_on_a_hand_written_repository_and_the_key_is_not() -> None:
    opened = open_repository(DivinityStyleRepo)
    text = opened.repo_path.read_text(encoding="utf-8")
    wanted = copy.deepcopy(opened.labels)
    wanted.never_shown = [NeverShownLabel("name", "Zen", "a test reason")]
    written = repository_text(opened, wanted, text)
    assert '        NeverShown("name", "Zen", "a test reason"),' in written
    assert "from idleonwikibot.repos._core.never_shown import NeverShown" in written
    assert written.count("\n") == text.count("\n") + 4
    wanted.key = "name"
    with pytest.raises(ValueError, match="hand-written"):
        repository_text(opened, wanted, text)


RENAMED = """[repositories]
A = "B"

[fields.AlphaRepo]
x1 = "first"

[fields.GammaRepo]
x1 = "third"
"""


def test_a_field_rename_gets_its_own_table_in_name_order() -> None:
    written = side_lists.add_field_renames(RENAMED, "BetaRepo", {"desc": "text"})
    assert '[fields.AlphaRepo]\nx1 = "first"\n\n[fields.BetaRepo]\ndesc = "text"\n\n[fields.GammaRepo]' in written


def test_a_rename_of_a_renamed_field_folds_the_chain() -> None:
    # `x1 -> first` then `first -> primary` is written `x1 -> primary` and
    # `first -> primary`, the shape the renamed-file test demands.
    written = side_lists.add_field_renames(RENAMED, "AlphaRepo", {"first": "primary"})
    assert '[fields.AlphaRepo]\nx1 = "primary"\nfirst = "primary"\n' in written


BONUS = """# header kept

[[field]]
repository = "LampWishRepo"
path = "desc"
verdict = "Mixed"

[[field]]
repository = "TalentRepo"
path = "detail.desc"
verdict = "Effect"
"""


def test_a_bonus_path_follows_its_field_and_others_stay() -> None:
    written = side_lists.rename_bonus_paths(BONUS, "TalentRepo", {"detail": "details"})
    assert 'path = "details.desc"' in written
    assert 'path = "desc"' in written
    assert written.startswith("# header kept")


def test_a_bonus_entry_is_appended_once_and_then_replaced() -> None:
    entry = side_lists.BonusEntry("XRepo", "text", "Effect", "prose", 3, 1, "what it grants")
    once = side_lists.add_bonus_field(BONUS, entry)
    twice = side_lists.add_bonus_field(once, entry)
    assert once == twice
    assert once.count('repository = "XRepo"') == 1


def test_a_route_is_written_and_its_fields_follow_a_rename() -> None:
    entry = side_lists.RouteEntry("PrizeRepo", "Source", "prize", 5, "handed to a winner")
    written = side_lists.add_route("[[route]]\nrepository = \"A\"\n", entry)
    assert 'fields = "prize"' in written
    assert 'fields = "reward"' in side_lists.rename_route_fields(written, "PrizeRepo", {"prize": "reward"})


def test_a_new_table_refuses_to_overwrite_its_files() -> None:
    opened = open_repository(GamingUpgradeRepo)
    labels = copy.deepcopy(opened.labels)
    labels.about = "One upgrade."
    for one in labels.columns:
        one.comment = one.comment or "evidence"
    with pytest.raises(save.Refused) as refused:
        save.plan_new(labels, ["a"] * 6, {})
    assert "idleonwikibot/models/world_5/gaming/gaming_fertilizer/gaming_upgrade.py already exists" in refused.value.reasons


def test_an_existing_rename_plans_its_side_lists_and_lists_its_readers() -> None:
    opened = open_repository(GamingUpgradeRepo)
    wanted = copy.deepcopy(opened.labels)
    wanted.columns[5].name = "text"
    wanted.columns[5].comment = "What the upgrade does."
    plan = save.plan_existing(opened, wanted, {})
    changed = set(plan.diffs())
    assert "idleonwikibot/overrides/names/renamed.toml" in changed
    assert "idleonwikibot/models/world_5/gaming/gaming_fertilizer/gaming_upgrade.py" in changed
    assert 'desc = "text"' in plan.after[save.RENAMED]
    assert plan.model_path == opened.model_path


def test_a_written_file_keeps_its_line_endings(tmp_path: Path) -> None:
    path = tmp_path / "x.py"
    path.write_bytes(b"a = 1\r\nb = 2\r\n")
    plan = save.SavePlan()
    plan.change(path, "a = 1\nb = 3\n")
    assert save.write(plan) == [path]
    assert path.read_bytes() == b"a = 1\r\nb = 3\r\n"
