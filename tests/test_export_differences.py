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
    # This is the whole point of the file. `ConstructionBuildingRepo.bonus` was an empty
    # string in all 27 rows for as long as nothing forced somebody to write a
    # sentence about it.
    verdicts = {"ConstructionBuildingRepo": Verdict(how="key=key", rows=27, changed=["bonus"])}
    found = declared_differences.complaints(verdicts, {})
    assert len(found) == 1
    assert "ConstructionBuildingRepo.bonus" in found[0]
    assert "not declared" in found[0]


def test_a_declaration_nothing_measures_is_a_complaint(tmp_path: Path) -> None:
    # A difference that was fixed leaves its reason behind, and a stale reason
    # reads exactly like a live one.
    entries = declared(
        '[changed.ConstructionBuildingRepo.bonus]\nreason = "the fork splits the description"\n',
        tmp_path,
    )
    found = declared_differences.complaints({}, entries)  # type: ignore[arg-type]
    assert len(found) == 1
    assert "no longer differs" in found[0]


def test_a_declared_difference_that_is_measured_is_quiet(tmp_path: Path) -> None:
    entries = declared(
        '[changed.ConstructionBuildingRepo.bonus]\nreason = "the fork splits the description"\n',
        tmp_path,
    )
    verdicts = {"ConstructionBuildingRepo": Verdict(how="key=key", rows=27, changed=["bonus"])}
    assert declared_differences.complaints(verdicts, entries) == []  # type: ignore[arg-type]


#: An unpaired repository, as the fork and this project actually hold bubbles:
#: 244 rows of ours, one per bubble, against 6 of theirs, one per cauldron.
UNPAIRED_VERDICT = Verdict(how="none", rows=0, ours_rows=244, theirs_rows=6)

#: What declaring one looks like.
UNPAIRED_ENTRY = '[unpaired.AlchemyBubbleRepo]\nreason = "ours is one row per bubble"\n'


class TestAnUnpairedRepository:
    """A repository whose rows do not pair contributes nothing, and used to.

    Its fields never reach `changed` or `gone` -- there is nothing to compare
    them across -- so before `unpaired` existed the accounting stayed quiet
    about it, and a repository nobody could compare passed by producing no
    findings.
    """

    def test_it_is_a_complaint_rather_than_silence(self) -> None:
        found = declared_differences.complaints({"AlchemyBubbleRepo": UNPAIRED_VERDICT}, {})
        assert len(found) == 1
        assert "unpaired `AlchemyBubbleRepo`" in found[0]

    def test_the_complaint_names_both_row_counts(self) -> None:
        # "The rows do not pair" without them says nothing anybody can act on.
        found = declared_differences.complaints({"AlchemyBubbleRepo": UNPAIRED_VERDICT}, {})
        assert "244" in found[0]
        assert "6" in found[0]

    def test_declaring_it_quiets_it(self, tmp_path: Path) -> None:
        entries = declared(UNPAIRED_ENTRY, tmp_path)
        verdicts = {"AlchemyBubbleRepo": UNPAIRED_VERDICT}
        assert declared_differences.complaints(verdicts, entries) == []  # type: ignore[arg-type]

    def test_a_declaration_for_a_repository_that_pairs_again_is_a_complaint(
        self, tmp_path: Path
    ) -> None:
        # The same rule as any other stale entry: it reads as a live one.
        entries = declared(UNPAIRED_ENTRY, tmp_path)
        paired = Verdict(how="key=key", rows=244, ours_rows=244, theirs_rows=244)
        found = declared_differences.complaints({"AlchemyBubbleRepo": paired}, entries)  # type: ignore[arg-type]
        assert len(found) == 1
        assert "no longer differs" in found[0]

    def test_an_unpaired_entry_states_a_reason_like_any_other(
        self, tmp_path: Path
    ) -> None:
        with pytest.raises(ValueError, match="states no reason"):
            declared('[unpaired.AlchemyBubbleRepo]\nreason = " "\n', tmp_path)


class TestTheGuardIsIntact:
    """The two cases the file exists for, held against the changes above."""

    def test_a_field_that_keeps_its_name_and_changes_its_values_still_fails(
        self,
    ) -> None:
        # `ConstructionBuildingRepo.bonus` was an empty string in all 27 rows for exactly as
        # long as nobody looked. No compiler on either side catches this one.
        verdicts = {"ConstructionBuildingRepo": Verdict(how="key=key", rows=27, changed=["bonus"])}
        found = declared_differences.complaints(verdicts, {})
        assert len(found) == 1
        assert "ConstructionBuildingRepo.bonus" in found[0]
        assert "not declared" in found[0]

    def test_a_renamed_field_whose_values_survive_needs_no_declaration(self) -> None:
        # A rename is mechanical and `ts_values` pairs it by value, so it lands
        # in `renamed` and never reaches the accounting. This is the case that
        # must not start costing an entry: naming an unnamed column is what this
        # project does.
        verdict = Verdict(how="key=key", rows=27, renamed=[("costInc", "costIncrement")])
        assert declared_differences.complaints({"ConstructionBuildingRepo": verdict}, {}) == []


def test_an_entry_that_states_no_reason_is_refused(tmp_path: Path) -> None:
    # An entry with no reason is a difference nobody explained wearing the
    # clothes of one somebody did.
    with pytest.raises(ValueError, match="states no reason"):
        declared('[changed.ConstructionBuildingRepo.bonus]\nreason = "  "\n', tmp_path)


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
    kinds = set(declared_differences.TABLES) | {declared_differences.UNPAIRED}
    assert {one.kind for one in entries.values()} <= kinds
    # An `unpaired` entry names a repository and no field; the other two name
    # both. A field slipping into the first would key against nothing.
    for one in entries.values():
        assert bool(one.field) is (one.kind != declared_differences.UNPAIRED)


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
