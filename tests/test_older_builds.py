"""An older build keeps no TypeScript and no search index; the newest build keeps both."""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.export.find_index import INDEX_FILE
from idleonwikibot.core.store import older_builds
from idleonwikibot.core.store.rederived_cache import STAMP


def _export(folder: Path) -> None:
    (folder / "repo").mkdir(parents=True)
    (folder / "repo" / "a.json").write_text("{}", encoding="utf-8")
    (folder / older_builds.TYPESCRIPT).mkdir()
    (folder / older_builds.TYPESCRIPT / "a.ts").write_text("x", encoding="utf-8")
    (folder / INDEX_FILE).write_bytes(b"x")


def test_every_build_but_the_newest_loses_its_typescript_and_index(tmp_path: Path) -> None:
    exported, rederived = tmp_path / "exported", tmp_path / "rederived"
    for label in ("1.22", "1.23", "latest"):
        _export(exported / label)
    entry = rederived / "abcdef123456"
    _export(entry / "exported" / entry.name)
    (entry / STAMP).write_text("{}", encoding="utf-8")
    found = older_builds.dropped(exported, rederived, "1.23")
    assert sorted(one.relative_to(tmp_path).as_posix() for one in found) == [
        "exported/1.22/find.sqlite",
        "exported/1.22/ts",
        "rederived/abcdef123456/exported/abcdef123456/find.sqlite",
        "rederived/abcdef123456/exported/abcdef123456/ts",
    ]
    assert older_builds.remove(found).files == 4
    assert (exported / "1.22" / "repo" / "a.json").is_file()
    assert (exported / "1.23" / older_builds.TYPESCRIPT / "a.ts").is_file()
    assert (exported / "latest" / INDEX_FILE).is_file()
    assert not older_builds.dropped(exported, rederived, "1.23")
