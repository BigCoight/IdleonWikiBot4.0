"""No Python file grows past 400 lines, and the files already over it only shrink.

``EXCEPTIONS`` names each file over the limit with its current length. A listed
file may not grow; a file that has come down to 400 lines or fewer, or is gone,
must leave the list (a split removes its row); a file not listed may not pass
400. Functions over 60 lines are reported as a warning with their count, not
failed.
"""

from __future__ import annotations

import ast
import warnings
from pathlib import Path

LIMIT = 400
FUNCTION_LIMIT = 60
ROOT = Path(__file__).resolve().parent.parent
SOURCES = ("idleonwikibot", "tests")

#: Files over the limit, with their length. Only ever shrinks.
EXCEPTIONS: dict[str, int] = {
    "idleonwikibot/core/app/capture_view.py": 428,
    "idleonwikibot/core/app/publish.py": 467,
    "idleonwikibot/core/app/server.py": 931,
    "idleonwikibot/core/app/views.py": 1453,
    "idleonwikibot/core/bonuses/places.py": 450,
    "idleonwikibot/core/bonuses/resolve.py": 473,
    "idleonwikibot/core/bonuses/stacking.py": 444,
    "idleonwikibot/core/bonuses/terms.py": 416,
    "idleonwikibot/core/cli/archive.py": 401,
    "idleonwikibot/core/cli/resolve.py": 406,
    "idleonwikibot/core/cli/sweep.py": 645,
    "idleonwikibot/core/cli/wiki.py": 974,
    "idleonwikibot/core/coverage/not_yet_read.py": 552,
    "idleonwikibot/core/diff/canonical.py": 403,
    "idleonwikibot/core/diff/changelog.py": 1554,
    "idleonwikibot/core/diff/data.py": 402,
    "idleonwikibot/core/diff/logic.py": 754,
    "idleonwikibot/core/diff/presentation.py": 507,
    "idleonwikibot/core/diff/reading.py": 813,
    "idleonwikibot/core/diff/structure.py": 876,
    "idleonwikibot/core/diff/whole.py": 463,
    "idleonwikibot/core/export/images.py": 640,
    "idleonwikibot/core/export/ts_export.py": 566,
    "idleonwikibot/core/extract/code_literals.py": 738,
    "idleonwikibot/core/extract/evaluate.py": 527,
    "idleonwikibot/core/extract/grants.py": 407,
    "idleonwikibot/core/extract/indexes.py": 776,
    "idleonwikibot/core/extract/maps.py": 480,
    "idleonwikibot/core/extract/mbs_pass.py": 600,
    "idleonwikibot/core/extract/mbs_types.py": 439,
    "idleonwikibot/core/extract/rolls.py": 973,
    "idleonwikibot/core/extract/scene_code.py": 1817,
    "idleonwikibot/core/extract/writes.py": 423,
    "idleonwikibot/core/logic/annotate.py": 421,
    "idleonwikibot/core/logic/dispatch.py": 676,
    "idleonwikibot/core/logic/handlers.py": 425,
    "idleonwikibot/core/logic/highlight.py": 447,
    "idleonwikibot/core/logic/layout.py": 636,
    "idleonwikibot/core/logic/rewrite.py": 406,
    "idleonwikibot/core/logic/rewrite_effects.py": 481,
    "idleonwikibot/core/logic/rewrite_expressions.py": 539,
    "idleonwikibot/core/logic/rewrite_statements.py": 466,
    "idleonwikibot/core/logic/run_rule.py": 548,
    "idleonwikibot/core/logic/simplify_hoists.py": 482,
    "idleonwikibot/core/logic/simplify_scaffolding.py": 774,
    "idleonwikibot/core/logic/values.py": 664,
    "idleonwikibot/core/naming/subjects/save_slots.py": 462,
    "idleonwikibot/core/naming/verdicts.py": 416,
    "idleonwikibot/core/store/archive.py": 794,
    "idleonwikibot/core/store/capture.py": 497,
    "idleonwikibot/core/store/new.py": 526,
    "idleonwikibot/core/store/release.py": 588,
    "idleonwikibot/core/store/report.py": 578,
    "idleonwikibot/core/store/sprites.py": 872,
    "idleonwikibot/core/store/update.py": 677,
    "idleonwikibot/core/tools/assets/asset_families.py": 417,
    "idleonwikibot/core/tools/checks/oracle.py": 476,
    "idleonwikibot/core/tools/checks/statements.py": 437,
    "idleonwikibot/core/tools/checks/value_bundle.py": 529,
    "idleonwikibot/core/tools/labelling/existing.py": 423,
    "idleonwikibot/core/tools/port/port.py": 624,
    "idleonwikibot/core/tools/port/port_coverage.py": 534,
    "idleonwikibot/core/tools/port/ts_changelog.py": 451,
    "idleonwikibot/core/tools/port/ts_values.py": 487,
    "idleonwikibot/core/tools/reports/index_atlas.py": 526,
    "idleonwikibot/core/tools/reports/question_finders.py": 780,
    "idleonwikibot/core/tools/reports/question_renderers.py": 558,
    "idleonwikibot/core/tools/reports/repo_overlap.py": 867,
    "idleonwikibot/core/tools/reports/unnamed_columns.py": 420,
    "idleonwikibot/core/tools/saves/save_slot_report.py": 544,
    "idleonwikibot/core/tools/saves/save_slots.py": 618,
    "idleonwikibot/core/tools/saves/save_spans.py": 459,
    "idleonwikibot/core/tools/scenes/map_diff.py": 506,
    "idleonwikibot/core/tools/scenes/map_picture.py": 1515,
    "idleonwikibot/core/wiki/changelog_history.py": 503,
    "idleonwikibot/core/wiki/changelog_page.py": 962,
    "idleonwikibot/core/wiki/changes.py": 590,
    "idleonwikibot/core/wiki/client.py": 599,
    "idleonwikibot/core/wiki/columns.py": 459,
    "idleonwikibot/core/wiki/picture_index.py": 424,
    "idleonwikibot/core/wiki/rule_formula.py": 576,
    "idleonwikibot/core/wiki/subject.py": 699,
    "idleonwikibot/core/wiki/update_checks.py": 428,
    "idleonwikibot/core/wiki/update_day.py": 542,
    "idleonwikibot/core/wiki/upload.py": 503,
    "idleonwikibot/facts/dungeons/frog_cauldron.py": 425,
    "idleonwikibot/facts/enemy/boss_rules.py": 678,
    "idleonwikibot/facts/item/anvil_recipe_unlocks.py": 717,
    "idleonwikibot/facts/misc/darts_rules.py": 409,
    "idleonwikibot/facts/misc/event_box_drop.py": 429,
    "idleonwikibot/facts/misc/event_boxes.py": 419,
    "idleonwikibot/facts/misc/event_minigames.py": 646,
    "idleonwikibot/facts/misc/killroy_room_rules.py": 406,
    "idleonwikibot/facts/misc/killroy_shop_rules.py": 407,
    "idleonwikibot/facts/shapes/fills.py": 437,
    "idleonwikibot/facts/shapes/holes.py": 616,
    "idleonwikibot/facts/shapes/offer.py": 476,
    "idleonwikibot/facts/shapes/trace.py": 408,
    "idleonwikibot/facts/world5/hole/justice_rules.py": 679,
    "idleonwikibot/facts/world7/table_rules.py": 577,
    "idleonwikibot/models/base.py": 427,
    "idleonwikibot/repos/base.py": 701,
    "idleonwikibot/repos/item/item_source_repo.py": 556,
    "idleonwikibot/repos/item/sources/rewards.py": 415,
    "idleonwikibot/repos/misc/asset_repo.py": 491,
    "idleonwikibot/repos/misc/stat_bonus_repo.py": 457,
    "idleonwikibot/repos/misc/text_mark_readout_repo.py": 420,
    "idleonwikibot/repos/overrides.py": 1548,
    "idleonwikibot/repos/talent/talent_book_repo.py": 589,
    "idleonwikibot/subjects/bonuses.py": 737,
    "idleonwikibot/subjects/construction.py": 411,
    "idleonwikibot/subjects/enemy.py": 583,
    "idleonwikibot/subjects/events/page.py": 557,
    "idleonwikibot/subjects/gaming.py": 558,
    "tests/conftest.py": 429,
    "tests/test_app_server.py": 411,
    "tests/test_app_views.py": 864,
    "tests/test_archive.py": 456,
    "tests/test_archive_inputs.py": 1467,
    "tests/test_bonuses.py": 604,
    "tests/test_changelog_hiding.py": 900,
    "tests/test_changelog_pages.py": 922,
    "tests/test_cli.py": 531,
    "tests/test_cost_formula.py": 489,
    "tests/test_diffs.py": 921,
    "tests/test_enemy_group.py": 466,
    "tests/test_item_source_repo.py": 1030,
    "tests/test_layout.py": 433,
    "tests/test_logic.py": 1387,
    "tests/test_questions.py": 640,
    "tests/test_rederive_is_asked_for.py": 562,
    "tests/test_save_slots.py": 605,
    "tests/test_scene_code.py": 482,
    "tests/test_simplify.py": 971,
    "tests/test_sprites.py": 874,
    "tests/test_wiki_changed_only.py": 434,
    "tests/test_wiki_prose.py": 404,
    "tests/test_wiki_upload.py": 1306,
}


def _lengths() -> dict[str, int]:
    found: dict[str, int] = {}
    for top in SOURCES:
        for path in sorted((ROOT / top).rglob("*.py")):
            found[path.relative_to(ROOT).as_posix()] = len(path.read_text(encoding="utf-8").splitlines())
    return found


def test_no_file_passes_the_limit_or_grows_past_its_listed_length() -> None:
    over = {
        name: length
        for name, length in _lengths().items()
        if length > EXCEPTIONS.get(name, LIMIT)
    }
    assert not over, f"over {LIMIT} lines, or longer than their listed length: {over}"


def test_a_file_that_came_down_leaves_the_list() -> None:
    lengths = _lengths()
    stale = [name for name in EXCEPTIONS if lengths.get(name, 0) <= LIMIT]
    assert not stale, f"listed but at or under {LIMIT} lines (or gone): remove their rows: {stale}"


def test_a_listed_length_is_not_loose() -> None:
    lengths = _lengths()
    loose = {name: (listed, lengths[name]) for name, listed in EXCEPTIONS.items() if name in lengths and lengths[name] < listed}
    assert not loose, f"shorter than listed: lower the row to the current length: {loose}"


def test_long_functions_are_reported() -> None:
    long: list[str] = []
    for name in _lengths():
        tree = ast.parse((ROOT / name).read_text(encoding="utf-8"))
        long += [
            f"{name}:{node.lineno} {node.name}"
            for node in ast.walk(tree)
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
            and node.end_lineno is not None
            and node.end_lineno - node.lineno + 1 > FUNCTION_LIMIT
        ]
    if long:
        warnings.warn(f"{len(long)} functions are over {FUNCTION_LIMIT} lines", stacklevel=1)
