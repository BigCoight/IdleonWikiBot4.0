"""The rename record, and every comparison reading a capture through it."""

from __future__ import annotations

from typing import Any

import pytest

from idleonwikibot.core.diff.data import diff_keyed
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.models.base import Model
from idleonwikibot.repos import renamed
from idleonwikibot.repos.registry import all_repositories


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
        for path, new in fields.items():
            if "." in path:
                continue
            assert path not in keys, f"{repo}.{path} is renamed but still exported"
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
