"""`exported/latest/` is committed, so what puts a file in it is a git decision.

Three of these pin something that has already gone wrong once: a link followed
by `git worktree remove --force` deleted seven captures, a merge would make the
folder the union of every build, and `images/` is 15,000 PNGs that delta badly.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.store.latest import LATEST, refresh


def _capture(root: Path, label: str, files: dict[str, str]) -> Path:
    directory = root / label
    for name, body in files.items():
        path = directory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    return directory


def test_the_capture_is_mirrored_under_a_fixed_name(tmp_path: Path) -> None:
    _capture(tmp_path, "1.20b", {"repo/Card.json": "{}", "ts/Card.ts": "export {}"})
    assert refresh(tmp_path, "1.20b") == 2
    assert (tmp_path / LATEST / "repo/Card.json").read_text(encoding="utf-8") == "{}"


def test_a_file_the_new_capture_does_not_have_disappears(tmp_path: Path) -> None:
    # Merging would make `latest/` the union of every build ever captured, and a
    # diff over a union says nothing about a patch.
    _capture(tmp_path, "1.20", {"repo/Gone.json": "{}", "repo/Kept.json": "1"})
    refresh(tmp_path, "1.20")
    _capture(tmp_path, "1.20b", {"repo/Kept.json": "2"})
    refresh(tmp_path, "1.20b")
    assert not (tmp_path / LATEST / "repo/Gone.json").exists()
    assert (tmp_path / LATEST / "repo/Kept.json").read_text(encoding="utf-8") == "2"


def test_the_pictures_are_left_out(tmp_path: Path) -> None:
    # 15,000 PNGs that delta badly and rebuild from the archived pak. They are
    # gitignored inside `latest/`, so writing them would be silent waste.
    _capture(tmp_path, "1.20b", {"repo/Card.json": "{}", "images/Enemies/rat.png": "x"})
    assert refresh(tmp_path, "1.20b") == 1
    assert not (tmp_path / LATEST / "images").exists()



def test_the_handler_export_is_left_out(tmp_path: Path) -> None:
    # 17.6 MB on 1.22 that the archived bundle rebuilds; gitignored inside
    # `latest/`. The rules beside it are mirrored.
    _capture(
        tmp_path,
        "1.22",
        {
            "logic/_rules.json": "{}",
            "logic/_handlers.json": "{}",
            "logic/handlers/README.md": "x",
        },
    )
    assert refresh(tmp_path, "1.22") == 1
    assert (tmp_path / LATEST / "logic/_rules.json").exists()
    assert not (tmp_path / LATEST / "logic/_handlers.json").exists()
    assert not (tmp_path / LATEST / "logic/handlers").exists()

def test_it_is_a_copy_and_not_a_link(tmp_path: Path) -> None:
    # A junction into `archive/` was followed by `git worktree remove --force`
    # on 2026-08-28 and took seven captures with it. Nothing here links.
    _capture(tmp_path, "1.20b", {"repo/Card.json": "{}"})
    refresh(tmp_path, "1.20b")
    assert not (tmp_path / LATEST).is_symlink()
    (tmp_path / "1.20b" / "repo" / "Card.json").write_text("moved", encoding="utf-8")
    assert (tmp_path / LATEST / "repo/Card.json").read_text(encoding="utf-8") == "{}"


def test_refreshing_from_a_capture_that_is_not_there_raises(tmp_path: Path) -> None:
    # Leaving the previous build in place under the newest build's name is worse
    # than not refreshing: the folder would then say something untrue.
    _capture(tmp_path, "1.20", {"repo/Card.json": "{}"})
    refresh(tmp_path, "1.20")
    with pytest.raises(FileNotFoundError, match="1.21"):
        refresh(tmp_path, "1.21")


def test_export_can_mirror_its_build_onto_latest() -> None:
    import argparse

    from idleonwikibot.core.cli import export

    parser = argparse.ArgumentParser()
    export.add_parser(parser.add_subparsers())
    assert parser.parse_args(["export", "--version", "1.22", "--latest"]).latest is True
    assert parser.parse_args(["export", "--version", "1.22"]).latest is False
