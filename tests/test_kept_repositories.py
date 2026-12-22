"""A built repository taken from where it is kept is the one building it gives, and is built again when it would differ."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.export.kept_repositories import keeping
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.reads import Reads, recording
from idleonwikibot.repos._core.registry import by_name
from idleonwikibot.repos._core.version import Version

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
