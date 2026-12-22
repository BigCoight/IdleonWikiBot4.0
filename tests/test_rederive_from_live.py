"""A build an update has just made is its own re-derivation: its folders are taken, and nothing is derived again."""

from __future__ import annotations

import gzip
from pathlib import Path

import pytest

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.rederive import rederive, take_live
from idleonwikibot.core.store.rederived_cache import served

_LABEL = "9.9"
_ENTRY = VersionEntry(sha256="ab" * 32, captured="2026-01-01T00:00:00", directory="abababababab", label=_LABEL)
_PROBLEMS = '{"ArcadeBonusRepo": ["a row"]}'


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


@pytest.fixture(name="archive")
def _archive(tmp_path: Path) -> Archive:
    archive = Archive(tmp_path / "archive")
    bundle = archive.bundle_path(_ENTRY.sha256)
    bundle.parent.mkdir(parents=True)
    bundle.write_bytes(gzip.compress(b"var a = 1;"))
    return archive


@pytest.fixture(name="generated")
def _generated(tmp_path: Path) -> Path:
    """The live folders of the build, as an update leaves them."""
    generated = tmp_path / "generated"
    _write(generated / "sections" / _LABEL / "_manifest.json", '{"sections": 1}')
    _write(generated / "sections" / _LABEL / "ItemList.json", "[1]")
    exported = generated / "exported" / _LABEL
    _write(exported / "logic" / "_rules.json", '{"One.rule": "body"}')
    _write(exported / "repo" / "Arcade" / "ArcadeBonusRepo.json", '{"one": {"name": "One"}}')
    _write(exported / "problems.json", _PROBLEMS)
    return generated


def test_the_live_folders_are_served_without_deriving_the_build(archive: Archive, generated: Path, tmp_path: Path) -> None:
    cache = tmp_path / "cache"
    assert take_live(archive, _ENTRY, generated / "sections", generated / "exported", cache)
    found = rederive(archive, _ENTRY, cache)
    assert not found.rebuilt
    folder = cache / _ENTRY.short_hash
    data = "".join((folder / Artefact.DATA.filename).read_text(encoding="utf-8").split())
    assert data == '{"Arcade/ArcadeBonusRepo":{"one":{"name":"One"}}}'
    assert (folder / "sections" / _ENTRY.short_hash / "ItemList.json").read_text(encoding="utf-8") == "[1]"
    assert (folder / "exported" / _ENTRY.short_hash / "problems.json").read_text(encoding="utf-8") == _PROBLEMS


def test_an_entry_that_stands_is_kept_and_a_build_without_its_bundle_is_not_taken(
    archive: Archive, generated: Path, tmp_path: Path,
) -> None:
    live = generated / "sections", generated / "exported"
    assert take_live(archive, _ENTRY, *live, tmp_path / "cache")
    assert not take_live(archive, _ENTRY, *live, tmp_path / "cache")
    archive.bundle_path(_ENTRY.sha256).unlink()
    assert not take_live(archive, _ENTRY, *live, tmp_path / "other")
    assert not served(tmp_path / "other" / _ENTRY.short_hash)
