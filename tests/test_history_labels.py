"""A history record follows its capture's label: a capture relabelled in the archive is found by its new name."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.store import generated_files, history
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry

SHA = "5" * 64


def test_a_held_record_takes_its_captures_current_label(tmp_path: Path) -> None:
    archive = Archive(tmp_path / "archive")
    archive.record(VersionEntry(sha256=SHA, captured="2026-01-01 00:00:00", directory="0.1.14", label="0.1.14"))
    root = tmp_path / "history"
    root.mkdir()
    name, key = history.EVENT_PRIZES
    box: dict[str, object] = {"build": "2021-04-08", "sha256": SHA, key: {"boxes": list[object]()}}
    held_file: dict[str, list[dict[str, object]]] = {"builds": [box]}
    (root / name).write_text(json.dumps(held_file))
    history.fill(root, [archive])
    held = generated_files.read_json(root / name)
    builds = held.get("builds") if isinstance(held, dict) else None
    assert isinstance(builds, list) and [one.get("build") for one in builds if isinstance(one, dict)] == ["0.1.14"]
