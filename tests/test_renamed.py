"""The rename record, and every comparison reading a capture through it."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.diff.data import diff_keyed
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core import renamed
from idleonwikibot.repos._core.registry import all_repositories


def _repositories() -> dict[str, Any]:
    return {repo.__name__: repo for repo in all_repositories()}


def _exported_keys(repo: Any) -> set[str]:
    """Every key the repository's rows can carry at the top level."""
    keys: set[str] = set()
    stack: list[type[Model]] = [repo.model_class()]
    while stack:
        model = stack.pop()
        keys |= {field.alias or name for name, field in model.model_fields.items()}
        stack.extend(model.__subclasses__())
    return keys


def test_every_renamed_repository_is_gone_and_its_new_name_exists() -> None:
    # An old name that is still a repository would put two repositories under
    # one name in every comparison; a new name that is not one would file a
    # capture's rows under nothing.
    current = _repositories()
    for old, new in renamed.renamed_repositories().items():
        assert old not in current, f"{old} is renamed but still a repository"
        assert new in current, f"{old} is renamed to {new}, which is not a repository"


def test_no_rename_is_renamed_again() -> None:
    # `A -> B` then `B -> C` must be written `A -> C`: the record is read in
    # one step, so a chain would stop at `B` and name nothing.
    olds = set(renamed.renamed_repositories())
    assert not olds & set(renamed.renamed_repositories().values())


def test_every_renamed_field_is_one_its_repository_now_carries() -> None:
    current = _repositories()
    for repo, fields in renamed.renamed_fields().items():
        assert repo in current, f"[fields.{repo}] names no repository"
        keys = _exported_keys(current[repo])
        flat = {
            path: one
            for path, new in fields.items()
            for path, one in (new.items() if isinstance(new, dict) else [(path, new)])
        }
        for path, new in flat.items():
            if "." in path:
                continue
            # A swap leaves an old name exported as another field's new one.
            still = path in keys and path not in flat.values()
            assert not still, f"{repo}.{path} is renamed but still exported"
            assert new in keys, f"{repo}.{path} is renamed to {new}, which is not exported"


def test_a_renamed_repository_compares_as_the_same_repository() -> None:
    # The capture stored before the rename files the rows under the old name.
    # Read as written, the report is one repository removed and another added,
    # with every row of both listed.
    old_name, new_name = next(iter(renamed.renamed_repositories().items()))
    rows = {"a": {"value": 1}}
    result = diff_keyed({f"Misc/{old_name}": rows}, {f"Misc/{new_name}": rows})
    assert [one.name for one in result.repos] == [new_name]
    assert not result.repos[0].only_in
    assert not result.repos[0].touched


def test_a_renamed_field_compares_as_the_same_field(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        renamed,
        "renamed_fields",
        lambda: {"SpelunkingUpgradeRepo": {"x1": "unlockedBy", "bonuses[].x3": "boosted"}},
    )
    old = {"Worlds/7/UpgradeRepo": {"a": {"x1": 3, "bonuses": [{"x3": 1}]}}}
    new = {"Worlds/7/SpelunkingUpgradeRepo": {"a": {"unlockedBy": 3, "bonuses": [{"boosted": 1}]}}}
    result = diff_keyed(old, new)
    assert not result.repos[0].touched


def test_a_capture_that_never_had_the_field_is_left_as_it_is() -> None:
    fields = {"bonuses[].x3": "boosted", "x1": "unlockedBy"}
    row = {"name": "Old", "bonuses": "not a list"}
    assert renamed._rename_path(row, fields) == row


@pytest.mark.archive
def test_1_21_against_1_22_reports_no_repository_removed_for_a_rename() -> None:
    # Both captures are stored under the names of their day. 1.22 read under
    # today's names against 1.21 read the same way must pair every repository
    # the two share, which is all of them but the ones 1.22 added.
    archive = Archive()
    try:
        old = archive.by_label("1.21").read(Artefact.DATA)
        new = archive.by_label("1.22").read(Artefact.DATA)
    except Exception as error:  # noqa: BLE001 -- an absent capture is a skip
        pytest.skip(f"1.21 or 1.22 is not archived here: {error}")
    result = diff_keyed(old, new, "1.21", "1.22")
    gone = [one.name for one in result.repos if one.only_in == "1.21"]
    assert not set(gone) & set(renamed.renamed_repositories().values())
    assert not set(gone) & set(renamed.renamed_repositories())


def test_a_swap_of_two_fields_moves_both() -> None:
    # A column found to be misnamed moves its name to the right column, and
    # the right column's name on again. Applied in turn, `x1 -> x` would land
    # on `x` and then be carried on to `y` with it.
    row = {"x1": 908, "x": 21, "y": 30}
    moved = renamed._rename_path(row, {"x1": "x", "x": "y", "y": "requirementMin"})
    assert moved == {"x": 908, "y": 21, "requirementMin": 30}


def test_a_kind_of_row_gets_its_own_renames() -> None:
    # One key, two meanings: on a charm `x1` is the charm's number and on a
    # gemstone the hue of its sparkles. Renaming by key alone would call one
    # of them by the other's name.
    fields = {"kind=charm": {"x1": "charmNumber"}, "kind=gemstone": {"x1": "particleHue"}}
    rows = {"a": {"kind": "charm", "x1": "3"}, "b": {"kind": "gemstone", "x1": "130"}}
    assert renamed._current_rows(rows, fields) == {
        "a": {"kind": "charm", "charmNumber": "3"},
        "b": {"kind": "gemstone", "particleHue": "130"},
    }


def test_a_row_naming_a_renamed_repository_reads_unchanged() -> None:
    # An item's source records which repository it came from. A capture stored
    # before the rename says the old name, and every such row -- 6,097 of them
    # in 1.22 -- would otherwise read as changed.
    old_name, new_name = next(iter(renamed.renamed_repositories().items()))
    old = {"Item/ItemRepo": {"Copper": {"sources": [{"origin": old_name}]}}}
    new = {"Item/ItemRepo": {"Copper": {"sources": [{"origin": new_name}]}}}
    assert not diff_keyed(old, new).repos[0].touched


def test_a_row_already_under_todays_names_is_left_alone() -> None:
    # Both sides of a comparison go through the record. Applying a swap to the
    # side that is already current would swap it back.
    current = {"x": 908, "y": 21, "requirementMin": 30}
    assert renamed._rename_path(current, {"x1": "x", "x": "y", "y": "requirementMin"}) == current
