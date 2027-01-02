"""A stored comparison read under today's names, and which of its repositories are published."""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.diff import stored_change
from idleonwikibot.core.diff.data import (
    ExportDiff,
    FieldChange,
    RepoDiff,
    RowChange,
)
from idleonwikibot.core.wiki import changelog_store
from idleonwikibot.core.wiki.changelog_page.marking import published_in
from idleonwikibot.models._core.exported_data import ExportedRow
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.renamed import stored_repositories

#: Two builds' labels, which a cost's rule is looked up by.
OLD, NEW = "1.00", "1.01"


def _stored(tmp_path: Path, repos: dict[str, dict[str, ExportedRow]], changed: list[RowChange] | None = None) -> stored_change.Stored:
    """A pair's stored change holding ``repos``' rows, new unless ``changed`` lists them, saved and read back."""
    diff = ExportDiff(OLD, NEW, [
        RepoDiff(name, "Old Folder", added=[] if changed else list(rows), changed=changed or [], rows=rows, order=list(rows))
        for name, rows in repos.items()
    ])
    counts = {name: len(rows) for name, rows in repos.items()}
    changelog_store.save(tmp_path, stored_change.Stored(OLD, NEW, "rederived", "", diff, dict.fromkeys(counts, 1), counts))
    found = stored_change.load(tmp_path, OLD, NEW)
    assert found is not None
    return found


def test_a_renamed_repository_keeps_the_rows_an_older_comparison_stored(tmp_path: Path) -> None:
    found = _stored(tmp_path, {"GemShopRepo": {"1": {"item": "Pearl5", "x1": 3, "shopName": "Pearl"}}})
    (repo,) = found.diff.repos
    assert (repo.name, repo.category, repo.added) == ("GemShopItemRepo", "Account/Gem Shop", ["1"])
    assert repo.rows["1"] == {"item": "Pearl5", "purchaseIndex": 3, "shopName": "Pearl"}
    assert found.rows_after == {"GemShopItemRepo": 1}
    assert changelog_store.draw(found).tables == 1


def test_a_changed_field_renamed_since_reads_under_its_new_name(tmp_path: Path) -> None:
    changed = [RowChange("1", (FieldChange("x1", 3, 4),))]
    found = _stored(tmp_path, {"GemShopRepo": {"1": {"item": "Pearl5", "x1": 4}}}, changed)
    assert found.diff.repos[0].changed[0].fields == (FieldChange("purchaseIndex", 3, 4),)


def test_rows_of_a_gone_repository_go_where_the_pair_holds_todays_too(tmp_path: Path) -> None:
    found = _stored(tmp_path, {"CovePriceRepo": {"0": {"rule": "Cost"}}, "CoveUpgradeRepo": {"0": {"name": "Opal Find"}}})
    assert [(one.name, one.rows) for one in found.diff.repos] == [("CoveUpgradeRepo", {"0": {"name": "Opal Find"}})]


def test_every_gone_name_is_gone_and_leads_to_a_repository() -> None:
    known = {one.__name__ for one in all_repositories()}
    assert not known & stored_repositories().keys()
    assert set(stored_repositories().values()) <= known


def test_a_source_is_drawn_where_no_repository_joining_it_was_compared(tmp_path: Path) -> None:
    alone = {"CoveUpgradeRepo": 24}
    assert "CoveUpgradeRepo" in published_in(alone)
    assert "CoveUpgradeRepo" not in published_in({**alone, "Cove": 24})
    assert "ItemDetailRepo" not in published_in({"ItemDetailRepo": 5})
    rows: dict[str, dict[str, ExportedRow]] = {"CoveUpgradeRepo": {"0": {"name": "Opal Find", "description": "Get +1 opal"}}}
    assert changelog_store.draw(_stored(tmp_path, rows)).tables == 1
