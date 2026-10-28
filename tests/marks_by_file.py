"""Marks a whole test file from here, where adding a line to the file itself would grow a file over its length."""

from __future__ import annotations

from pathlib import Path

import pytest

#: Test files that build the bonus index (every repository) over a cut: about 30 s a file.
BONUS_INDEX_FILES = frozenset({
    "test_bonuses", "test_code_fact_tables", "test_map_files", "test_max_levels", "test_named_bonuses",
    "test_screen_formulas",
})


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        if Path(str(item.fspath)).stem in BONUS_INDEX_FILES:
            item.add_marker(pytest.mark.bonus_index)
