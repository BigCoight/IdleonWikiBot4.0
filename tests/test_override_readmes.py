"""Each override folder's README is what its files' headers say, and every file states its check."""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.tools.reports import override_readmes
from idleonwikibot.paths import OVERRIDES_DIR

pytestmark = [pytest.mark.guard, pytest.mark.lists]


@pytest.mark.parametrize("folder", sorted(override_readmes.CLAIMS))
def test_a_folder_readme_is_what_its_headers_render(folder: str) -> None:
    written = (OVERRIDES_DIR / folder / override_readmes.README).read_text(encoding="utf-8")
    assert written == override_readmes.render(folder), (
        f"overrides/{folder}/README.md differs from its files' headers: "
        "run `python -m idleonwikibot.core.tools.reports.override_readmes`"
    )


def test_every_override_file_states_its_check() -> None:
    assert override_readmes.unchecked() == []


def test_a_file_without_a_check_line_is_refused(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = tmp_path / "tables"
    folder.mkdir()
    monkeypatch.setattr(override_readmes, "FOLDER_OF", {"plain": "tables", "held": "tables"})
    (folder / "plain.toml").write_text("# A list nobody checks.\n#\n# WRITTEN BY CODE: no.\nnames = []\n",
                                       encoding="utf-8")
    (folder / "held.toml").write_text("# NOT CHECKABLE: a choice.\n#\n# A list.\n", encoding="utf-8")
    assert override_readmes.unchecked(tmp_path) == ["tables/plain"]
    held = {one.stem: one for one in override_readmes.rows("tables", tmp_path)}
    assert held["held"].controls == "A list."
    assert held["held"].check == "NOT CHECKABLE: a choice."
    assert held["plain"].written == "no"
