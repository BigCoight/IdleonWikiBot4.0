"""A stored pair is compared again only for a repository whose code or rows moved, and only that repository is."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import cast

from idleonwikibot.core.diff import fingerprints, stored_change
from idleonwikibot.core.diff.data import ExportDiff
from idleonwikibot.core.diff.subjects import UNRESOLVED
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.code_reach import package_reach
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.report import Changelog, Comparison
from idleonwikibot.core.wiki import changelog_store
from idleonwikibot.models._core.exported_data import ExportedData, ExportedRow
from idleonwikibot.repos._core.registry import all_repositories

CARD, FORGE = "CardRepo", "ForgeUpgradeRepo"

type Rows = dict[str, dict[str, ExportedRow]]


def _keyed(cards: int, forge: int) -> Rows:
    return {"Cards/CardRepo": {"A0": {"displayName": "Frog Card", "perTier": cards}},
            "World 1/Forge/ForgeUpgradeRepo": {"0": {"name": "New Forge Slot", "maxLevel": forge}}}


@dataclass
class _Capture:
    """What a comparison reads of a capture; one with no rows fails where they are read."""

    label: str
    directory: Path
    rows: Rows | None
    has_bundle: bool = False
    archive: None = None

    def data(self) -> ExportedData:
        if self.rows is None:
            raise AssertionError("an older pair's capture was read")
        return ExportedData(values=self.rows)


def _build(label: str, rows: Rows | None, tmp_path: Path) -> ArchivedVersion:
    return cast("ArchivedVersion", _Capture(label, tmp_path / label, rows))


def _saved(tmp_path: Path, old: Rows, new: Rows) -> stored_change.Stored:
    """The pair ``a`` to ``b`` compared whole and saved."""
    diff = fingerprints.compared(old, new, ExportDiff("a", "b"), [one.rpartition("/")[2] for one in {**old, **new}])
    made = Comparison(artefact=Artefact.DATA, title="", body="", result=diff)
    builds = [_build(label, rows, tmp_path) for label, rows in (("a", old), ("b", new))]
    changelog_store.kept(Changelog(old=builds[0], new=builds[1], comparisons=[made], mode="m"), UNRESOLVED, tmp_path)
    found = stored_change.load(tmp_path, "a", "b")
    assert found is not None
    return found


def _changed(stored: stored_change.Stored) -> dict[str, list[tuple[str, object, object]]]:
    return {repo.name: [(one.field, one.before, one.after) for row in repo.changed for one in row.fields] for repo in stored.diff.repos}


def test_a_new_build_is_compared_and_no_older_pair_is_read(tmp_path: Path) -> None:
    _saved(tmp_path, _keyed(1, 5), _keyed(2, 5))
    first, second, third = (_build(label, None, tmp_path) for label in "abc")
    todo = changelog_store.pending([(first, second), (second, third)], tmp_path, recompare=[])
    assert [(old.label, new.label) for old, new, _why, _moved in todo] == [("b", "c")]


def test_a_pair_is_pending_for_the_repository_whose_code_moved(tmp_path: Path) -> None:
    stored = _saved(tmp_path, _keyed(1, 5), _keyed(2, 5))
    stored.code_digests[CARD] = "other code"
    changelog_store.save(tmp_path, stored)
    pair = _build("a", None, tmp_path), _build("b", None, tmp_path)
    assert [moved for _old, _new, _why, moved in changelog_store.pending([pair], tmp_path, recompare=[])] == [{CARD}]
    assert not changelog_store.pending([pair], tmp_path, recompare=[FORGE])
    assert not changelog_store.pending([pair], tmp_path)


def test_only_what_moved_is_compared_and_the_result_is_the_whole_comparison(tmp_path: Path) -> None:
    previous = _saved(tmp_path, _keyed(1, 5), _keyed(2, 6))
    old, new = _keyed(1, 5), _keyed(3, 6)
    builds = [_build(label, rows, tmp_path) for label, rows in (("a", old), ("b", new))]
    stored, again = changelog_store.compared_again(builds[0], builds[1], previous, [], UNRESOLVED, tmp_path)
    assert again == {CARD}
    assert _changed(stored) == {CARD: [("perTier", 1, 3)], FORGE: [("maxLevel", 5, 6)]}


def test_a_named_repository_alone_is_compared_and_the_others_keep_all_they_recorded(tmp_path: Path) -> None:
    previous = _saved(tmp_path, _keyed(1, 5), _keyed(2, 6))
    previous.code_digests[FORGE] = "other code"
    builds = [_build(label, rows, tmp_path) for label, rows in (("a", _keyed(1, 5)), ("b", _keyed(3, 7)))]
    stored, _again = changelog_store.compared_again(builds[0], builds[1], previous, [CARD], UNRESOLVED, tmp_path, others=False)
    assert _changed(stored) == {CARD: [("perTier", 1, 3)], FORGE: [("maxLevel", 5, 6)]}
    assert stored.code_digests[FORGE] == "other code"
    assert stored.rows_digests[FORGE] == previous.rows_digests[FORGE]


def test_a_pair_that_recorded_no_code_stands_until_a_repository_is_named() -> None:
    assert not fingerprints.moved({})
    assert fingerprints.moved({}, ["CardRep?"]) == {CARD}
    assert fingerprints.unknown(["CardRep?", "NoSuchRepo"]) == ["NoSuchRepo"]


def test_a_models_code_is_its_own_repositories_alone() -> None:
    modules = {one.__name__: one.__module__ for one in all_repositories()}
    card, forge = (package_reach().modules([modules[one]], recorded=True) for one in (CARD, FORGE))
    model = "idleonwikibot.models.cards.card"
    assert model in card and model not in forge
    assert fingerprints.code_of(["NoSuchRepo"]) == {"NoSuchRepo": fingerprints.GONE}
