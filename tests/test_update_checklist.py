"""The update-day checklist's parts, each on a few rows."""

from __future__ import annotations

import json
import os
from pathlib import Path

from idleonwikibot.core.wiki import update_day


def test_a_section_that_gained_columns_names_the_models_reading_fewer() -> None:
    changes = update_day.width_changes(
        {"ArtifactInfo": 15, "Same": 3},
        {"ArtifactInfo": 17, "Same": 3},
        {"ArtifactInfo": (("SailingArtifactRepo", 15), ("TextMarkReadoutRepo", 0))},
    )
    assert [(c.section, c.before, c.after) for c in changes] == [("ArtifactInfo", 15, 17)]
    assert "SailingArtifactRepo reads 15 of 17 columns: MISSES 2" in changes[0].readers
    assert "TextMarkReadoutRepo" in changes[0].readers, "a model declaring no width is not called short"


def test_a_sections_width_is_the_one_every_row_shares() -> None:
    widths = update_day.section_widths({"A": [[1, 2], [3, 4]], "B": [[1], [2, 3]], "C": {"x": [1, 2, 3]}, "D": []})
    assert widths == {"A": 2, "C": 3}


def test_a_fact_refused_or_lost_is_a_break_with_its_readers() -> None:
    breaks = update_day.fact_breaks(
        {"coral_rules": "piece 1 matches nothing"}, ["coral_rules", "old_rule", "kept"], ["kept"],
        {"coral_rules": ("Module:CoralReef/data.json",)},
    )
    assert [(b.name, b.pages) for b in breaks] == [("coral_rules", ("Module:CoralReef/data.json",)), ("old_rule", ())]
    assert breaks[1].why == "the build holds no record of it"


def test_a_repository_that_falls_errors_or_halves_is_listed() -> None:
    found = update_day.repository_counts(
        {"Zero": 160, "Gone": 7, "Half": 100, "Fine": 10, "Errored": 5},
        {"Zero": 0, "Half": 40, "Fine": 12, "Errored": 5},
        errors=["Errored"],
    )
    assert {r.name: r.note for r in found} == {
        "Errored": "failed to build",
        "Gone": "no rows exported",
        "Half": "lost at least half its rows",
        "Zero": "fell to zero",
    }


def test_a_repository_that_held_every_row_of_a_section_that_grew_is_stalled() -> None:
    found = update_day.stalled(
        {"Chapters": 6, "Other": 10},
        {"Chapters": 7, "Other": 10},
        {"ChapterRepo": ("Chapters",), "OtherRepo": ("Other",), "SliceRepo": ("Chapters",)},
        {"ChapterRepo": 6, "OtherRepo": 10, "SliceRepo": 2},
        {"ChapterRepo": 6, "OtherRepo": 10, "SliceRepo": 2},
    )
    assert [r.name for r in found] == ["ChapterRepo"], "a repository reading a slice never matched its section"
    assert "grew by 1" in found[0].note


def test_a_row_whose_id_stayed_and_name_moved_is_a_rename() -> None:
    old = json.dumps({"items": [{"internalName": "WWcoin", "name": "Medallion"}, {"internalName": "A", "name": "Alpha"}]})
    new = json.dumps({"items": [{"internalName": "WWcoin", "name": "Commemorative Coin"}, {"internalName": "A", "name": "Alpha"}]})
    [one] = update_day.renames("Module:Item/data.json", old, new)
    assert (one.id, one.old, one.new) == ("WWcoin", "Medallion", "Commemorative Coin")


def test_only_the_pictures_of_changed_rows_are_wanted_and_only_missing_ones_are_listed() -> None:
    old = json.dumps({"_tables": {"t": {"key": "name", "rows": [{"name": "A", "image": "A.png"}]}}})
    new = json.dumps(
        {"_tables": {"t": {"key": "name", "rows": [{"name": "A", "image": "A.png"}, {"name": "B", "image": "B.png"}, {"name": "C", "image": "C.gif"}]}}}
    )
    assert update_day.picture_names(old, new) == ["B.png", "C.gif"]
    assert update_day.picture_names(None, new) == ["A.png", "B.png", "C.gif"]
    assert update_day.missing_pictures(["B.png", "C.gif"], lambda batch: {"B.png"}) == ["C.gif"]


def test_a_note_for_a_row_that_was_renamed_names_the_nearest_row() -> None:
    problems = ["Data:Cooking Notes line 4: plates|Kebabs matches no row"]
    [line] = update_day.orphaned_notes(problems, {"plates": ["Kebab", "Soup"]}, {"plates": ["Kebabs", "Soup"]})
    assert "was on the live page and is gone" in line
    assert "nearest row now: Kebab" in line


def test_each_patch_note_is_set_beside_what_the_changelog_holds() -> None:
    notes = "1. New monster Magni Pufferfin\n- Arcade shop shows 3x\n\nok"
    lines = update_day.patch_lines(notes, "## Monsters\nadded Magni Pufferfin\nArcade Shop gained 3x")
    assert lines[0].text == "New monster Magni Pufferfin"
    assert "Magni Pufferfin" in lines[0].found
    assert "Arcade" in lines[1].found
    assert len(lines) == 2, "a line too short to be a note is dropped"


def test_the_report_has_a_section_for_every_part_and_names_a_part_that_did_not_run() -> None:
    found = update_day.Findings("1.23", "1.22", last_review=".claude/context/updates/1.22.md")
    found.skipped["4-7. wiki parts"] = "--offline"
    text = update_day.render(found)
    for heading in ("1. Gained", "1b. Sections", "2. Facts", "3. Repositories", "4. Pages", "5. Renamed", "6. Pictures", "7. Notes", "8. Patch"):
        assert f"## {heading}" in text
    assert "NOT RUN 4-7. wiki parts: --offline" in text
    assert "Read first: .claude/context/updates/1.22.md" in text


def test_the_wiki_files_call_is_ready_for_the_pictures_that_have_a_sprite() -> None:
    found = update_day.Findings("1.23", "1.22")
    found.pictures = [
        update_day.Picture("A.png", "assets/A.png", "Module:X/data.json"),
        update_day.Picture("B.png", "no sprite: 0 assets are named B.png", "Module:X/data.json"),
    ]
    assert 'wiki-files --version 1.23 --file "A.png"' in update_day.render(found)
    assert '"B.png"' not in update_day.render(found).split("wiki-files", 1)[1]


def test_the_last_review_is_the_newest_earlier_one(tmp_path: Path) -> None:
    for name in ("1.21.md", "1.22.md", "1.23.md", "1.22-checklist.md"):
        (tmp_path / name).write_text("x", encoding="utf-8")
    assert update_day.last_review(tmp_path, "1.23").endswith("1.22.md")
    assert update_day.last_review(tmp_path / "none", "1.23") == ""


def test_an_entry_marked_as_padding_by_hand_is_listed_with_its_place(tmp_path: Path) -> None:
    (tmp_path / "tables").mkdir()
    lines = ["[[chapter]]", 'name = "One"', "", "[[chapter]]", 'name = "FILLER"', "placeholder = true"]
    (tmp_path / "tables" / "chapters.toml").write_text(os.linesep.join(lines), encoding="utf-8")
    (tmp_path / "other.toml").write_text('key = "x"', encoding="utf-8")
    assert update_day.hand_marked_padding(tmp_path) == ["tables/chapters.toml: FILLER (chapter[1])"]


def test_the_spelunking_chapters_mark_no_padding_by_hand() -> None:
    # A chapter is padding only while the build's rows say so; the override
    # that called chapter 7 padding after the game filled it is gone.
    from idleonwikibot import paths

    assert not any("spelunking_chapters.toml" in one for one in update_day.hand_marked_padding(paths.OVERRIDES_DIR))


def test_animations_to_send_carry_the_upload_command() -> None:
    found = update_day.Findings("1.23", "1.22")
    found.animations = ["new version: File:Coins.gif <- ItemDrop/Coins.gif", "no wiki file: Npc/Sprites/New One.gif"]
    text = update_day.render(found)
    assert "6b. Animations" in text and "New One.gif" in text
    assert "wiki-animations --version 1.23 --upload" in text


def test_unread_bonus_rows_are_listed_as_part_3b() -> None:
    found = update_day.Findings("1.23", "1.22")
    found.unread = ["ClamworksPromotionRepo 2: +10 LV/day for Kattlekruk bubbles"]
    text = update_day.render(found)
    assert "3b. Bonus rows no code asks for" in text and "Kattlekruk" in text


def test_the_repositories_the_changelog_holds_back_are_listed() -> None:
    found = update_day.Findings("1.23", "1.22")
    found.held = {"StatueFlairRepo": "1.23: `MenagerieStuff(...)` is not bound"}
    text = update_day.render(found)
    assert "## 3c. Repositories the changelog holds back: fix each before publishing it (1)" in text
    assert "- StatueFlairRepo: 1.23: `MenagerieStuff(...)` is not bound" in text


def test_bonus_text_against_effect_rows_are_listed_as_part_3d() -> None:
    found = update_day.Findings("1.23", "1.22")
    found.text_effect = ["OneRepo 16 (multiplier read as a percentage): 'by {x', read in Drops"]
    text = update_day.render(found)
    assert "## 3d. Bonus text against effect: judge each in text_effect.toml (1)" in text and "'by {x'" in text
