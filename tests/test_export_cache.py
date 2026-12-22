"""The export's cache and its worker pool write what a serial, uncached export writes."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.export import run
from idleonwikibot.core.export.cache import ENTRY, FORMAT, Entry, ExportCache
from idleonwikibot.core.export.kept_work import Asked
from idleonwikibot.core.export.run import export_all
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from tests.test_export import WidgetRepo


def written(root: Path) -> dict[str, bytes]:
    """Every file under ``root`` by relative path, with its bytes."""
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file()
    }


def widgets(tmp_path: Path, rows: list[list[str]]) -> Version:
    directory = tmp_path / "sections" / "1.19"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "Widgets.json").write_text(json.dumps(rows), encoding="utf-8")
    (directory / "Other.json").write_text("[]", encoding="utf-8")
    return Version("1.19", tmp_path / "sections")


@pytest.fixture(autouse=True)
def only_widgets(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(run, "all_repositories", lambda: [WidgetRepo])
    monkeypatch.setattr(run, "by_name", lambda name: WidgetRepo)


class TestReuse:
    rows = [["Real_One", "500"], ["Other", "700"]]

    def export(self, tmp_path: Path, rows: list[list[str]], out: str) -> run.ExportSummary:
        return export_all(widgets(tmp_path, rows), tmp_path / out, cache=tmp_path / "cache")

    def test_unchanged_inputs_are_reused_and_write_the_same_files(self, tmp_path: Path) -> None:
        first = self.export(tmp_path, self.rows, "one")
        second = self.export(tmp_path, self.rows, "two")
        assert first.reused == []
        assert second.reused == ["WidgetRepo"]
        assert written(tmp_path / "one") == written(tmp_path / "two")

    def test_a_changed_section_it_read_rebuilds(self, tmp_path: Path) -> None:
        self.export(tmp_path, self.rows, "one")
        second = self.export(tmp_path, [["Real_One", "501"]], "two")
        assert second.reused == []
        assert b"501" in (tmp_path / "two/repo/World 6/Sneaking/WidgetRepo.json").read_bytes()

    def test_a_section_it_did_not_read_does_not_rebuild(self, tmp_path: Path) -> None:
        self.export(tmp_path, self.rows, "one")
        (tmp_path / "sections/1.19/Other.json").write_text('[["x"]]', encoding="utf-8")
        assert self.export(tmp_path, self.rows, "two").reused == ["WidgetRepo"]

    def test_changed_code_rebuilds(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        self.export(tmp_path, self.rows, "one")
        monkeypatch.setattr("idleonwikibot.core.export.cache.code_digest", lambda: "other code")
        assert self.export(tmp_path, self.rows, "two").reused == []

    def test_without_a_cache_nothing_is_reused(self, tmp_path: Path) -> None:
        summary = export_all(widgets(tmp_path, self.rows), tmp_path / "one")
        assert summary.reused == []


class TestWorkers:
    def test_a_pool_writes_what_one_process_writes(
        self,
        extracted: Callable[[str], Version],
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        version = extracted("1.22")
        some = [one for one in all_repositories() if one(version).sections_present()][:12]
        monkeypatch.setattr(run, "all_repositories", lambda: some)
        serial = export_all(version, tmp_path / "serial", workers=1)
        pooled = export_all(Version(version.version, version.sections_root), tmp_path / "pooled", workers=3)
        assert serial.rows == pooled.rows > 0
        assert written(tmp_path / "serial") == written(tmp_path / "pooled")


def test_a_reader_stands_on_any_standing_copy_of_what_it_read(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Two copies of one repository can stand at once; which was used last decides nothing for its readers."""

    def key(_self: ExportCache, name: str, asked: Asked, _models: list[tuple[str, str]], _deps: dict[str, str]) -> str:
        return f"{name}-{asked.sections[0]}"

    def entry(name: str, held: str, deps: dict[str, str]) -> None:
        folder = tmp_path / name / held
        folder.mkdir(parents=True)
        kept = Entry(format=FORMAT, key=f"{name}-{held}", asked=Asked(sections=[held], repositories=list(deps)), deps=deps, models=[])
        (folder / ENTRY).write_text(kept.model_dump_json(), encoding="utf-8")

    monkeypatch.setattr(ExportCache, "key", key)
    entry("Below", "one", {})
    entry("Reader", "x", {"Below": "Below-one"})
    entry("Below", "two", {})
    entry("Gone", "x", {"Below": "Below-three"})
    store = ExportCache(tmp_path, widgets(tmp_path / "build", []), False, {})
    assert set(store.standing("Below")) == {"Below-one", "Below-two"}
    assert store.resolve("Reader") is not None
    assert store.resolve("Gone") is None
