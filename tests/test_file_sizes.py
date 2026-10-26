"""No Python file grows past 400 lines, and the files already over it only shrink.

``EXCEPTIONS`` names each file over the limit with its current length. A listed
file may not grow; a file that has come down to 400 lines or fewer, or is gone,
must leave the list (a split removes its row); a file not listed may not pass
400. Functions over 60 lines are reported as a warning with their count, not
failed.

A file's length leaves out its import block (the imports at its top, from the
first to the last): a split or a move rewrites import paths, which adds lines
without adding code.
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
    "idleonwikibot/core/app/publish.py": 446,
    "idleonwikibot/core/app/server.py": 887,
    "idleonwikibot/core/app/views.py": 1403,
    "idleonwikibot/core/bonuses/places.py": 427,
    "idleonwikibot/core/bonuses/resolve.py": 464,
    "idleonwikibot/core/bonuses/stacking.py": 408,
    "idleonwikibot/core/bonuses/terms.py": 403,
    "idleonwikibot/core/cli/sweep.py": 582,
    "idleonwikibot/core/cli/wiki.py": 920,
    "idleonwikibot/core/coverage/not_yet_read.py": 528,
    "idleonwikibot/core/diff/changelog.py": 1523,
    "idleonwikibot/core/diff/logic.py": 729,
    "idleonwikibot/core/diff/presentation.py": 491,
    "idleonwikibot/core/diff/reading.py": 807,
    "idleonwikibot/core/diff/structure.py": 849,
    "idleonwikibot/core/diff/whole.py": 452,
    "idleonwikibot/core/export/images.py": 622,
    "idleonwikibot/core/export/ts_export.py": 551,
    "idleonwikibot/core/extract/code_literals.py": 717,
    "idleonwikibot/core/extract/evaluate.py": 516,
    "idleonwikibot/core/extract/indexes.py": 758,
    "idleonwikibot/core/extract/maps.py": 471,
    "idleonwikibot/core/extract/mbs_pass.py": 571,
    "idleonwikibot/core/extract/mbs_types.py": 430,
    "idleonwikibot/core/extract/rolls.py": 956,
    "idleonwikibot/core/extract/scene_code.py": 1805,
    "idleonwikibot/core/extract/writes.py": 414,
    "idleonwikibot/core/logic/annotate.py": 404,
    "idleonwikibot/core/logic/dispatch.py": 663,
    "idleonwikibot/core/logic/handlers.py": 404,
    "idleonwikibot/core/logic/highlight.py": 439,
    "idleonwikibot/core/logic/layout.py": 629,
    "idleonwikibot/core/logic/rewrite_effects.py": 473,
    "idleonwikibot/core/logic/rewrite_expressions.py": 514,
    "idleonwikibot/core/logic/rewrite_statements.py": 454,
    "idleonwikibot/core/logic/run_rule.py": 528,
    "idleonwikibot/core/logic/simplify_hoists.py": 465,
    "idleonwikibot/core/logic/simplify_scaffolding.py": 755,
    "idleonwikibot/core/logic/values.py": 652,
    "idleonwikibot/core/naming/subjects/save_slots.py": 428,
    "idleonwikibot/core/naming/verdicts.py": 410,
    "idleonwikibot/core/store/archive.py": 770,
    "idleonwikibot/core/store/capture.py": 475,
    "idleonwikibot/core/store/new.py": 512,
    "idleonwikibot/core/store/release.py": 579,
    "idleonwikibot/core/store/report.py": 560,
    "idleonwikibot/core/store/sprites.py": 843,
    "idleonwikibot/core/store/update.py": 607,
    "idleonwikibot/core/tools/checks/oracle.py": 453,
    "idleonwikibot/core/tools/checks/statements.py": 423,
    "idleonwikibot/core/tools/checks/value_bundle.py": 520,
    "idleonwikibot/core/tools/port/port.py": 615,
    "idleonwikibot/core/tools/port/port_coverage.py": 523,
    "idleonwikibot/core/tools/port/ts_changelog.py": 437,
    "idleonwikibot/core/tools/port/ts_values.py": 480,
    "idleonwikibot/core/tools/reports/index_atlas.py": 508,
    "idleonwikibot/core/tools/reports/question_finders.py": 760,
    "idleonwikibot/core/tools/reports/question_renderers.py": 537,
    "idleonwikibot/core/tools/reports/repo_overlap.py": 850,
    "idleonwikibot/core/tools/reports/unnamed_columns.py": 407,
    "idleonwikibot/core/tools/saves/save_slot_report.py": 530,
    "idleonwikibot/core/tools/saves/save_slots.py": 592,
    "idleonwikibot/core/tools/saves/save_spans.py": 424,
    "idleonwikibot/core/tools/scenes/map_diff.py": 493,
    "idleonwikibot/core/tools/scenes/map_picture.py": 1467,
    "idleonwikibot/core/wiki/changelog_history.py": 484,
    "idleonwikibot/core/wiki/changelog_page.py": 927,
    "idleonwikibot/core/wiki/changes.py": 570,
    "idleonwikibot/core/wiki/client.py": 580,
    "idleonwikibot/core/wiki/columns.py": 442,
    "idleonwikibot/core/wiki/picture_index.py": 406,
    "idleonwikibot/core/wiki/rule_formula.py": 552,
    "idleonwikibot/core/wiki/subject.py": 656,
    "idleonwikibot/core/wiki/update_day.py": 528,
    "idleonwikibot/core/wiki/upload.py": 491,
    "idleonwikibot/facts/dungeons/frog_cauldron.py": 407,
    "idleonwikibot/facts/enemy/boss_rules.py": 648,
    "idleonwikibot/facts/item/anvil_recipe_unlocks.py": 700,
    "idleonwikibot/facts/misc/event_minigames.py": 627,
    "idleonwikibot/facts/shapes/fills.py": 416,
    "idleonwikibot/facts/shapes/holes.py": 609,
    "idleonwikibot/facts/shapes/offer.py": 456,
    "idleonwikibot/facts/world5/hole/justice_rules.py": 661,
    "idleonwikibot/facts/world7/table_rules.py": 554,
    "idleonwikibot/models/base.py": 421,
    "idleonwikibot/repos/base.py": 678,
    "idleonwikibot/repos/item/item_source_repo.py": 481,
    "idleonwikibot/repos/misc/asset_repo.py": 468,
    "idleonwikibot/repos/misc/stat_bonus_repo.py": 420,
    "idleonwikibot/repos/misc/text_mark_readout_repo.py": 406,
    "idleonwikibot/repos/talent/talent_book_repo.py": 541,
    "idleonwikibot/subjects/bonuses.py": 694,
    "idleonwikibot/subjects/enemy.py": 541,
    "idleonwikibot/subjects/events/page.py": 538,
    "idleonwikibot/subjects/gaming.py": 515,
    "tests/conftest.py": 410,
    "tests/test_app_views.py": 844,
    "tests/test_archive.py": 441,
    "tests/test_archive_inputs.py": 1425,
    "tests/test_bonuses.py": 585,
    "tests/test_changelog_hiding.py": 876,
    "tests/test_changelog_pages.py": 900,
    "tests/test_cli.py": 517,
    "tests/test_cost_formula.py": 429,
    "tests/test_diffs.py": 902,
    "tests/test_enemy_group.py": 445,
    "tests/test_item_source_repo.py": 1006,
    "tests/test_layout.py": 423,
    "tests/test_logic.py": 1361,
    "tests/test_questions.py": 617,
    "tests/test_rederive_is_asked_for.py": 538,
    "tests/test_save_slots.py": 573,
    "tests/test_scene_code.py": 467,
    "tests/test_simplify.py": 965,
    "tests/test_sprites.py": 854,
    "tests/test_wiki_changed_only.py": 410,
    "tests/test_wiki_upload.py": 1282,
}


def _lengths() -> dict[str, int]:
    found: dict[str, int] = {}
    for top in SOURCES:
        for path in sorted((ROOT / top).rglob("*.py")):
            found[path.relative_to(ROOT).as_posix()] = length(path.read_text(encoding="utf-8"))
    return found


def length(text: str) -> int:
    """The lines of ``text`` outside its import block: the module's leading imports
    (``if TYPE_CHECKING:`` blocks of imports among them), first to last."""
    body = ast.parse(text).body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
        body = body[1:]
    imports = []
    for node in body:
        if not (isinstance(node, ast.Import | ast.ImportFrom) or _imports_only(node)):
            break
        imports.append(node)
    lines = len(text.splitlines())
    if not imports:
        return lines
    return lines - ((imports[-1].end_lineno or imports[-1].lineno) - imports[0].lineno + 1)


def _imports_only(node: ast.stmt) -> bool:
    return isinstance(node, ast.If) and all(isinstance(one, ast.Import | ast.ImportFrom) for one in node.body)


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
