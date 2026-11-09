"""One generated folder, the main checkout's; a worktree writes only into its branch's overlay.

A worktree reads the shared folder in place and writes what it rebuilds under
``generated/branches/<branch>/``; a read takes the overlay's copy when it holds one.
These tests build a temporary repository and worktree rather than touching the real folder.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

from idleonwikibot import paths
from idleonwikibot.core.tools import overlays

needs_git = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")


def _git(cwd: Path, *argv: str) -> None:
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *argv], cwd=cwd, check=True, capture_output=True)


def _repository_with_worktree(tmp_path: Path, branch: str = "task/side") -> tuple[Path, Path]:
    main = tmp_path / "main"
    main.mkdir()
    _git(main, "init", "-q")
    (main / "README.md").write_text("x", encoding="utf-8")
    _git(main, "add", "README.md")
    _git(main, "commit", "-q", "-m", "first")
    worktree = tmp_path / "wt"
    _git(main, "worktree", "add", "-q", "-b", branch, str(worktree))
    return main, worktree


@needs_git
class TestWhereACheckoutWrites:
    def test_the_main_checkout_writes_the_shared_folder(self, tmp_path: Path) -> None:
        main, _worktree = _repository_with_worktree(tmp_path)
        assert paths.branch_of(main) is None
        assert paths.overlay_root(main, environ={}) is None
        assert paths.generated_of(main, environ={}) == main / "generated"

    def test_a_worktree_writes_its_branch_s_overlay_in_the_main_checkout(self, tmp_path: Path) -> None:
        main, worktree = _repository_with_worktree(tmp_path)
        shared = main.resolve() / "generated"
        assert paths.shared_generated_root(worktree, environ={}) == shared
        assert paths.branch_of(worktree) == "task-side"
        assert paths.generated_of(worktree, environ={}) == shared / paths.BRANCHES / "task-side"

    def test_a_named_folder_is_written_in_place_with_no_overlay(self, tmp_path: Path) -> None:
        _main, worktree = _repository_with_worktree(tmp_path)
        named = tmp_path / "elsewhere"
        environ = {paths.GENERATED_VAR: str(named)}
        assert paths.overlay_root(worktree, environ) is None
        assert paths.generated_of(worktree, environ) == named

    def test_a_folder_outside_git_is_its_own_main_checkout(self, tmp_path: Path) -> None:
        assert paths.generated_of(tmp_path, environ={}) == tmp_path / "generated"


class TestReading:
    @staticmethod
    def _tree(tmp_path: Path) -> tuple[Path, Path]:
        shared = tmp_path / "generated"
        overlay = shared / paths.BRANCHES / "side"
        (shared / "sections" / "1").mkdir(parents=True)
        (shared / "sections" / "1" / "a.json").write_text("shared", encoding="utf-8")
        (shared / "sections" / "1" / "b.json").write_text("shared", encoding="utf-8")
        (shared / "sections" / "2").mkdir()
        (overlay / "sections" / "1").mkdir(parents=True)
        (overlay / "sections" / "1" / "b.json").write_text("overlay", encoding="utf-8")
        return shared, overlay

    def test_the_overlay_s_copy_wins_and_the_shared_one_fills_in(self, tmp_path: Path) -> None:
        shared, overlay = self._tree(tmp_path)
        found = {name: paths.reading(overlay / "sections" / "1" / name, overlay, shared).read_text(encoding="utf-8")
                 for name in ("a.json", "b.json")}
        assert found == {"a.json": "shared", "b.json": "overlay"}

    def test_a_path_outside_the_overlay_is_read_as_it_is(self, tmp_path: Path) -> None:
        shared, overlay = self._tree(tmp_path)
        elsewhere = tmp_path / "other" / "a.json"
        assert paths.reading(elsewhere, overlay, shared) == elsewhere

    def test_a_listing_joins_both_with_the_overlay_first(self, tmp_path: Path) -> None:
        shared, overlay = self._tree(tmp_path)
        listed = paths.listing(overlay / "sections", overlay, shared)
        assert [(one.parent.parent.name, one.name) for one in listed] == [("side", "1"), ("generated", "2")]
        files = paths.listing(overlay / "sections" / "1", overlay, shared)
        assert [one.read_text(encoding="utf-8") for one in files] == ["overlay", "shared"]


class TestRemovingAnOverlay:
    def test_one_overlay_goes_by_name_and_the_shared_folder_stays(self, tmp_path: Path) -> None:
        shared = tmp_path / "generated"
        (shared / "sections" / "1").mkdir(parents=True)
        (shared / "sections" / "1" / "a.json").write_text("x", encoding="utf-8")
        root = shared / paths.BRANCHES
        for name in ("one", "two"):
            (root / name / "sections").mkdir(parents=True)
            (root / name / "sections" / "a.json").write_text("x", encoding="utf-8")
        assert overlays.remove("one", root).files == 1
        assert overlays.held(root) == ["two"]
        assert (shared / "sections" / "1" / "a.json").is_file()

    def test_a_name_that_leaves_the_folder_is_refused(self, tmp_path: Path) -> None:
        root = tmp_path / "generated" / paths.BRANCHES
        root.mkdir(parents=True)
        for name in ("..", "", "missing"):
            with pytest.raises(KeyError):
                overlays.remove(name, root)
        assert root.is_dir()
