"""The package's habits hold to lists that only shrink.

Each habit is counted by ``core/tools/checks/habits.py``. A place not listed may not
have the habit; a listed place may not have more of it than its row says; a row that
no longer applies leaves the list. Fix a case by using the seam named in its test.
"""

from __future__ import annotations

from collections import Counter

import pytest

from idleonwikibot.core.tools.checks import habits
from idleonwikibot.paths import PACKAGE_ROOT

pytestmark = pytest.mark.guard

PRIVATE_IMPORTS: dict[str, int] = {
    "core/app/handlers_view.py": 1,
    "core/app/views/asset_previews.py": 1,
    "core/app/views/changelog.py": 1,
    "core/app/views/comparison.py": 1,
    "core/app/views/data.py": 2,
    "core/app/views/review.py": 1,
    "core/app/views/rules.py": 3,
    "core/bonuses/flow.py": 1,
    "core/bonuses/stacking.py": 12,
    "core/cli/wiki_changes.py": 1,
    "core/diff/canonical.py": 2,
    "core/diff/changelog/data_pages.py": 1,
    "core/diff/changelog/one_sided.py": 7,
    "core/diff/changelog/rows.py": 6,
    "core/diff/changelog/values.py": 6,
    "core/diff/structure/edits.py": 18,
    "core/diff/structure/parse.py": 2,
    "core/diff/structure/term_edits.py": 13,
    "core/diff/structure/terms.py": 3,
    "core/extract/evaluate.py": 3,
    "core/extract/evaluate_calls.py": 1,
    "core/extract/evaluate_operators.py": 1,
    "core/extract/rolls/conditions.py": 4,
    "core/extract/rolls/reader.py": 3,
    "core/extract/rolls/statements.py": 4,
    "core/extract/rolls/values.py": 2,
    "core/extract/scene_code/animations.py": 3,
    "core/extract/scene_code/arrangement.py": 6,
    "core/extract/scene_code/backgrounds.py": 1,
    "core/extract/scene_code/creations.py": 4,
    "core/extract/scene_code/events.py": 1,
    "core/extract/scene_code/growth.py": 3,
    "core/extract/scene_code/portals.py": 4,
    "core/extract/scene_code/questions.py": 3,
    "core/extract/shared_statements.py": 4,
    "core/logic/annotate.py": 1,
    "core/logic/rewrite.py": 1,
    "core/logic/rewrite_effects.py": 3,
    "core/logic/rewrite_expressions.py": 3,
    "core/logic/rewrite_idioms.py": 2,
    "core/logic/rewrite_operators.py": 3,
    "core/logic/rewrite_returns.py": 2,
    "core/logic/rewrite_sequences.py": 6,
    "core/logic/rewrite_statements.py": 4,
    "core/logic/shorthand.py": 1,
    "core/logic/simplify.py": 4,
    "core/logic/simplify_hoists.py": 1,
    "core/logic/values.py": 1,
    "core/store/archive.py": 2,
    "core/store/archive_edits.py": 1,
    "core/tools/checks/distortion.py": 1,
    "core/tools/checks/rules_against_the_game.py": 1,
    "core/tools/scenes/animated_crop.py": 1,
    "core/tools/scenes/map_picture/backdrops.py": 1,
    "core/tools/scenes/map_picture/created.py": 1,
    "core/tools/scenes/map_picture/paste.py": 4,
    "core/tools/scenes/map_picture/render.py": 3,
    "core/tools/scenes/map_picture/report.py": 1,
    "core/wiki/changelog_page/page.py": 1,
    "core/wiki/changelog_page/rows.py": 2,
    "core/wiki/rule_formula.py": 1,
    "core/wiki/subject.py": 1,
    "core/wiki/subject_checks.py": 3,
    "core/wiki/subject_declare.py": 7,
    "core/wiki/subject_values.py": 1,
    "facts/shapes/scenes.py": 1,
    "repos/_core/base.py": 3,
    "repos/_core/overrides/__init__.py": 5,
    "subjects/talents/talent_book_library/talent_book_library.py": 1,
}
LAYER_BREAKS: dict[str, int] = {
    "models/events/event_pet_era.py -> facts": 1,
    "models/items/tables.py -> repos": 1,
    "repos/world_7/luminous_menagerie/menagerie_boost_repo.py -> core.wiki": 1,
    "repos/world_7/luminous_menagerie/menagerie_jelly_repo.py -> core.wiki": 1,
}
PRINTS: dict[str, int] = {
    "core/app/publish.py": 5,
    "core/app/server.py": 3,
    "core/extract/fact_history.py": 1,
    "core/server/auth.py": 1,
    "core/wiki/animation_files.py": 5,
    "core/wiki/asset_files.py": 1,
    "core/wiki/bonus_notes_check.py": 2,
    "core/wiki/card_check.py": 4,
    "core/wiki/client.py": 1,
    "core/wiki/help_check.py": 5,
}
BROAD_EXCEPTS: dict[str, int] = {
    "core/app/catalogue.py": 1,
    "core/app/preparing.py": 1,
    "core/app/server.py": 1,
    "core/cli/sweep.py": 2,
    "core/cli/update.py": 1,
    "core/cli/wiki_changes.py": 3,
    "core/cli/wiki_pictures.py": 1,
    "core/coverage/column_reads.py": 1,
    "core/export/parts.py": 1,
    "core/store/steps.py": 1,
    "core/tools/checks/oracle.py": 1,
    "core/wiki/card_check.py": 1,
    "core/wiki/changelog_store.py": 1,
    "core/wiki/data_pages.py": 1,
}
RAW_WIKI_CALLS: dict[str, int] = {
    "core/cli/update_checklist.py": 1,
    "core/cli/wiki_item_migrate.py": 3,
    "core/wiki/animation_files.py": 3,
    "core/wiki/asset_files.py": 1,
    "core/wiki/card_check.py": 2,
    "core/wiki/files.py": 3,
    "core/wiki/files_client.py": 4,
    "core/wiki/help_check.py": 2,
    "core/wiki/help_index.py": 1,
    "core/wiki/maintenance.py": 1,
    "core/wiki/read_client.py": 4,
    "core/wiki/render_client.py": 4,
    "core/wiki/sandbox.py": 4,
    "core/wiki/sandbox_client.py": 3,
    "core/wiki/write_client.py": 6,
}


def _grown(found: Counter[str], listed: dict[str, int]) -> dict[str, int]:
    return {key: n for key, n in found.items() if n > listed.get(key, 0)}


def _stale(found: Counter[str], listed: dict[str, int]) -> dict[str, tuple[int, int]]:
    return {key: (n, found.get(key, 0)) for key, n in listed.items() if found.get(key, 0) < n}


def test_no_new_import_of_another_modules_private_name() -> None:
    grown = _grown(habits.private_imports(), PRIVATE_IMPORTS)
    assert not grown, f"import of a `_name` from another module: give the shared function a public name where it belongs: {grown}"


def test_private_import_rows_are_not_loose() -> None:
    stale = _stale(habits.private_imports(), PRIVATE_IMPORTS)
    assert not stale, f"fewer than listed (listed, found): lower or remove the rows: {stale}"


def test_the_layers_hold() -> None:
    grown = _grown(habits.layer_breaks(), LAYER_BREAKS)
    assert not grown, (
        f"an import upward (models <- repos/facts <- subjects <- core/cli, core/tools): "
        f"move the shared piece down to the lower layer: {grown}"
    )


def test_layer_rows_are_not_loose() -> None:
    stale = _stale(habits.layer_breaks(), LAYER_BREAKS)
    assert not stale, f"fixed: remove the rows: {stale}"


def test_no_dead_function() -> None:
    dead = habits.dead_functions()
    assert not dead, f"defined and never reached by name: delete it, or use it: {dead}"


def test_no_new_wiki_call_outside_the_client() -> None:
    grown = _grown(habits.raw_wiki_calls(), RAW_WIKI_CALLS)
    assert not grown, f"`._call(` outside core/wiki/client.py: add a named client method for the kind of call: {grown}"


def test_raw_wiki_call_rows_are_not_loose() -> None:
    stale = _stale(habits.raw_wiki_calls(), RAW_WIKI_CALLS)
    assert not stale, f"fewer than listed (listed, found): lower or remove the rows: {stale}"


def test_no_new_print_in_library_code() -> None:
    grown = _grown(habits.prints(), PRINTS)
    assert not grown, f"`print()` outside core/cli and core/tools: a command reports, a library returns or raises: {grown}"


def test_print_rows_are_not_loose() -> None:
    stale = _stale(habits.prints(), PRINTS)
    assert not stale, f"fewer than listed (listed, found): lower or remove the rows: {stale}"


def test_no_new_broad_except() -> None:
    grown = _grown(habits.broad_excepts(), BROAD_EXCEPTS)
    assert not grown, f"`except Exception` or a bare `except`: catch the error the call raises: {grown}"


def test_broad_except_rows_are_not_loose() -> None:
    stale = _stale(habits.broad_excepts(), BROAD_EXCEPTS)
    assert not stale, f"fewer than listed (listed, found): lower or remove the rows: {stale}"


def test_every_folder_of_modules_is_a_package() -> None:
    # Discovery walks packages: a folder without ``__init__.py`` is skipped
    # whole, and its subjects build no page without a word of warning.
    package = PACKAGE_ROOT
    bare = sorted(
        folder.relative_to(package).as_posix()
        for folder in [package, *package.rglob("*")]
        if folder.is_dir() and folder.name != "__pycache__"
        and any(folder.glob("*.py")) and not (folder / "__init__.py").exists()
    )
    assert bare == []
