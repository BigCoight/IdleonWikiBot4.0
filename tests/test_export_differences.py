"""Every difference from the 3.0 export is declared, and every declaration is real."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from idleonwikibot import paths
from idleonwikibot.core.tools.port import declared_differences
from idleonwikibot.core.tools.port.ts_changelog import REPORT, measure
from idleonwikibot.core.tools.port.ts_values import Verdict

#: The stamp `ts_changelog` writes at the top of the report, which is where the
#: comparison's two inputs are recorded. Read back rather than hardcoded: no
#: Python in this project holds the path to somebody else's checkout, and a
#: test that did would be the first.
STAMPED_SOURCE = re.compile(r"^- Source read: `(.+?)`", re.MULTILINE)
STAMPED_VERSION = re.compile(r"^- Our export: \*\*(.+?)\*\*", re.MULTILINE)


def declared(body: str, tmp_path: Path) -> dict[tuple[str, str, str], object]:
    path = tmp_path / "export_differences.toml"
    path.write_text(body, encoding="utf-8")
    return dict(declared_differences.load(path))


def test_a_difference_nobody_declared_is_a_complaint(tmp_path: Path) -> None:
    # This is the whole point of the file. `BuildingRepo.bonus` was an empty
    # string in all 27 rows for as long as nothing forced somebody to write a
    # sentence about it.
    verdicts = {"BuildingRepo": Verdict(how="key=key", rows=27, changed=["bonus"])}
    found = declared_differences.complaints(verdicts, {})
    assert len(found) == 1
    assert "BuildingRepo.bonus" in found[0]
    assert "not declared" in found[0]


def test_a_declaration_nothing_measures_is_a_complaint(tmp_path: Path) -> None:
    # A difference that was fixed leaves its reason behind, and a stale reason
    # reads exactly like a live one.
    entries = declared(
        '[changed.BuildingRepo.bonus]\nreason = "the fork splits the description"\n',
        tmp_path,
    )
    found = declared_differences.complaints({}, entries)  # type: ignore[arg-type]
    assert len(found) == 1
    assert "no longer differs" in found[0]


def test_a_declared_difference_that_is_measured_is_quiet(tmp_path: Path) -> None:
    entries = declared(
        '[changed.BuildingRepo.bonus]\nreason = "the fork splits the description"\n',
        tmp_path,
    )
    verdicts = {"BuildingRepo": Verdict(how="key=key", rows=27, changed=["bonus"])}
    assert declared_differences.complaints(verdicts, entries) == []  # type: ignore[arg-type]


def test_an_entry_that_states_no_reason_is_refused(tmp_path: Path) -> None:
    # An entry with no reason is a difference nobody explained wearing the
    # clothes of one somebody did.
    with pytest.raises(ValueError, match="states no reason"):
        declared('[changed.BuildingRepo.bonus]\nreason = "  "\n', tmp_path)


def test_a_missing_file_is_an_error_rather_than_an_empty_accounting(
    tmp_path: Path,
) -> None:
    # Treating it as empty would report every difference in the export as
    # undeclared, which reads as a catastrophe rather than as a missing file.
    with pytest.raises(FileNotFoundError):
        declared_differences.load(tmp_path / "absent.toml")


def test_the_shipped_accounting_is_readable_and_every_entry_states_a_reason() -> None:
    # `load` raises on an entry with no reason, so reaching the assertions at
    # all is most of what this checks.
    entries = declared_differences.load()
    assert all(one.reason for one in entries.values())
    assert {one.kind for one in entries.values()} <= set(declared_differences.TABLES)


def test_our_export_differs_from_the_fork_only_where_it_is_declared() -> None:
    """The guard, run over the real trees when this machine has them.

    Skipped rather than failed where it cannot: the 3.0-side export is somebody
    else's checkout and is not in this repository, so a machine without it can
    still run the suite. `ts_changelog --strict` is the same check with an exit
    code, for a machine that does have it.
    """
    report = REPORT.read_text(encoding="utf-8") if REPORT.is_file() else ""
    source = STAMPED_SOURCE.search(report)
    version = STAMPED_VERSION.search(report)
    if not source or not version:
        pytest.skip(f"{REPORT.name} has no source stamp; run ts_changelog first.")
    theirs = Path(source.group(1))
    ours = paths.EXPORTED_ROOT / version.group(1) / "ts"
    if not theirs.is_dir() or not ours.is_dir():
        pytest.skip(f"{theirs} or {ours} is not on this machine.")
    found = declared_differences.complaints(
        measure(ours, theirs), declared_differences.load()
    )
    assert found == [], "\n".join(found)


def test_a_repository_that_stops_being_exported_says_where_its_rows_went() -> None:
    # An exported file that disappears with nothing put in its place is the
    # failure the `retired` table exists to prevent.
    from idleonwikibot.repos.registry import all_repositories

    unwritten = {repo.__name__ for repo in all_repositories() if not repo.exported}
    assert unwritten - set(declared_differences.retired()) == set(), (
        "no longer exported and not declared in export_differences.toml: "
        + ", ".join(sorted(unwritten - set(declared_differences.retired())))
    )


def test_a_retired_repository_that_still_exports_is_a_stale_entry() -> None:
    # The other direction, and the one that rots quietly: a repository put back
    # into the export leaves its reason behind, and a stale reason reads exactly
    # like a live one. An entry naming no repository at all is allowed -- that
    # is a repository removed outright, and the entry is the record of it.
    from idleonwikibot.repos.registry import all_repositories

    still_exported = {repo.__name__ for repo in all_repositories() if repo.exported}
    stale = still_exported & set(declared_differences.retired())
    assert stale == set(), (
        "declared retired and still exported; delete the entry: "
        + ", ".join(sorted(stale))
    )


def test_a_retired_entry_that_names_no_replacement_is_refused(tmp_path: Path) -> None:
    path = tmp_path / "export_differences.toml"
    path.write_text('[retired.MonsterRepo]\nreason = "it was a copy"\n', encoding="utf-8")
    with pytest.raises(ValueError, match="no replacement"):
        declared_differences.retired(path)


def test_every_retired_entry_states_where_the_rows_are_now() -> None:
    for entry in declared_differences.retired().values():
        assert entry.replaced_by
        assert entry.reason
