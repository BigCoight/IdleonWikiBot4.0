"""A built repository taken from where it is kept is the one building it gives, and is built again when it would differ."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.reads import Reads, recording
from idleonwikibot.repos._core.registry import all_repositories, by_name
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts

#: One with display names, one holding other repositories, and one reading a repository in code.
SOME = ("AchievementRepo", "ArcadeShopBonusRepo", "NpcRepo")


def _load(version: Version, name: str) -> tuple[AnyRepository, Reads]:
    reads = Reads()
    with recording(reads):
        return by_name(name).load(version), reads


def _built_here(version: Version, monkeypatch: pytest.MonkeyPatch) -> list[str]:
    """The repositories ``version`` builds from now on, by name, as each is built."""
    built: list[str] = []
    loader = Loader.for_version(version)
    assert loader.kept is not None
    keep = loader.kept.keep

    def noted(one: AnyRepository) -> None:
        built.append(type(one).__name__)
        keep(one)

    monkeypatch.setattr(loader.kept, "keep", noted)
    return built


@pytest.mark.parametrize("name", SOME)
def test_a_kept_repository_is_the_one_building_it_gives(name: str, newest: Callable[[], Version], monkeypatch: pytest.MonkeyPatch) -> None:
    label, root = newest().version, newest().sections_root
    plain = Version(label, root)
    want, asked = _load(plain, name)
    _load(keeping(Version(label, root)), name)
    again = keeping(Version(label, root))
    built = _built_here(again, monkeypatch)
    got, got_asked = _load(again, name)
    assert built == []
    assert [(key, repr(row)) for key, row in got.items()] == [(key, repr(row)) for key, row in want.items()]
    assert got.version is again
    assert got_asked == asked
    # A reader's own record rests on what each repository beneath it read.
    assert Loader.for_version(again).repo_reads == Loader.for_version(plain).repo_reads
    assert again.problems_by_repository() == plain.problems_by_repository()
    # Every reader holds the loader's one instance, as when they are built.
    for attribute, dependency in type(got).dependencies().items():
        held: object = getattr(got, attribute)
        assert held is Loader.for_version(again).get(dependency)


def test_a_kept_combined_row_still_finds_the_rows_it_was_joined_from(newest: Callable[[], Version]) -> None:
    """A row's parts are found by the row object, and a loaded row is another object."""
    label, root = newest().version, newest().sections_root
    keeping_first = EnemyRules.load(keeping(Version(label, root)))
    loaded = EnemyRules.load(keeping(Version(label, root)))
    assert loaded is not keeping_first
    want = keeping_first.only(TempestDropsFacts)
    assert want is not None
    assert repr(loaded.only(TempestDropsFacts)) == repr(want)
    with pytest.raises(KeyError):
        loaded.part(keeping_first.as_list[0], TempestDropsFacts)


def _every_other_restored(version: Version, monkeypatch: pytest.MonkeyPatch, name: str) -> Version:
    """``version`` loading every kept repository but ``name``, which it builds."""
    kept = Loader.for_version(keeping(version)).kept
    assert kept is not None
    restore = kept.restore

    def others(one: type[AnyRepository]) -> AnyRepository | None:
        return None if one.__name__ == name else restore(one)

    monkeypatch.setattr(kept, "restore", others)
    monkeypatch.setattr(kept, "keep", _nothing)
    return version


def _rows(repository: AnyRepository) -> list[str]:
    return [repr(row) for _key, row in repository.items()]


def _nothing(_one: AnyRepository) -> None:
    """Keep nothing."""


@pytest.mark.slow
def test_every_repository_is_the_same_built_on_loaded_ones(newest: Callable[[], Version], monkeypatch: pytest.MonkeyPatch) -> None:
    """What a repository keeps of its rows beside the rows themselves is lost unseen where loading drops it."""
    label, root = newest().version, newest().sections_root
    first = keeping(Version(label, root))
    differ: list[str] = []
    for repository in all_repositories():
        if repository(first).missing_section() is not None:
            continue
        want = _rows(repository.load(first))
        beside = _every_other_restored(Version(label, root), monkeypatch, repository.__name__)
        if _rows(repository.load(beside)) != want:
            differ.append(repository.__name__)
    assert differ == []


def test_a_changed_section_builds_the_repository_again(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, newest: Callable[[], Version]) -> None:
    build = newest()
    folder = tmp_path / build.version
    folder.mkdir()
    for one in build.available_sections():
        (folder / f"{one}.json").write_bytes(build.file_bytes(f"{one}.json"))
    first = keeping(Version(build.version, tmp_path))
    _load(first, "AchievementRepo")
    read = sorted(Loader.for_version(first).repo_reads["AchievementRepo"].sections)[0]
    path = folder / f"{read}.json"
    path.write_bytes(path.read_bytes() + b"\n")
    second = keeping(Version(build.version, tmp_path))
    built = _built_here(second, monkeypatch)
    _load(second, "AchievementRepo")
    assert "AchievementRepo" in built
