"""`archive-old/` read in place from a worktree, and old labels routed to it.

`archive-old/` lives only in the main checkout and is ignored, and removing a
worktree deletes its ignored files without asking. So a worktree reads the main
checkout's copy where it is: no link, no copy, nothing written inside the
worktree. These tests build a temporary repository and worktree rather than
touching the real `archive-old/`.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

from idleonwikibot import paths
from idleonwikibot.core.cli import build_parser
from idleonwikibot.core.cli import sweep as sweep_cli
from idleonwikibot.core.cli.extract import _archived_pak
from idleonwikibot.core.cli.resolve import (
    NotExtracted,
    archive_for,
    bundle_for,
    sections_for,
)
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.sweep import before_renumbering
from idleonwikibot.core.store.versions import VersionLabel

needs_git = pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")


def _git(cwd: Path, *argv: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@t", *argv],
        cwd=cwd,
        check=True,
        capture_output=True,
    )


def _repository_with_worktree(tmp_path: Path) -> tuple[Path, Path]:
    """A main checkout holding `archive-old/`, and one worktree of it."""
    main = tmp_path / "main"
    main.mkdir()
    _git(main, "init", "-q")
    (main / "README.md").write_text("x", encoding="utf-8")
    _git(main, "add", "README.md")
    _git(main, "commit", "-q", "-m", "first")
    old = main / "archive-old"
    (old / "bundles").mkdir(parents=True)
    (old / "bundles" / "000000000000.js.gz").write_bytes(b"bundle")
    (old / "versions.toml").write_text("", encoding="utf-8")
    worktree = tmp_path / "wt"
    _git(main, "worktree", "add", "-q", "-b", "side", str(worktree))
    return main, worktree


def _files(root: Path) -> dict[str, bytes]:
    return {
        str(path.relative_to(root)): path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.is_file() and ".git" not in path.relative_to(root).parts
    }


def _capture(archive: Archive, sha: str, label: str, bundle: bytes) -> None:
    archive.versions.record(VersionLabel(sha256=sha, label=label))
    archive.register(
        VersionEntry(sha256=sha, label=label, captured="2026-01-01", directory=sha[:12])
    )
    archive.store_bundle(sha, bundle)


class TestTheMainCheckout:
    def test_a_directory_with_no_git_file_is_its_own_main_checkout(
        self, tmp_path: Path
    ) -> None:
        assert paths.main_checkout(tmp_path) == tmp_path

    @needs_git
    def test_a_worktree_finds_the_main_checkout_from_its_git_file(
        self, tmp_path: Path
    ) -> None:
        main, worktree = _repository_with_worktree(tmp_path)
        assert paths.main_checkout(worktree) == main.resolve()
        assert paths.main_checkout(main) == main

    @needs_git
    def test_a_worktree_reads_the_main_checkout_s_archive_old(
        self, tmp_path: Path
    ) -> None:
        main, worktree = _repository_with_worktree(tmp_path)
        assert paths.old_archive_root(worktree, environ={}) == main.resolve() / "archive-old"

    def test_the_environment_variable_overrides_it(self, tmp_path: Path) -> None:
        named = tmp_path / "elsewhere"
        environ = {paths.OLD_ARCHIVE_VAR: str(named)}
        assert paths.old_archive_root(tmp_path, environ=environ) == named

    def test_a_git_file_naming_no_gitdir_is_refused(self, tmp_path: Path) -> None:
        (tmp_path / ".git").write_text("something else", encoding="utf-8")
        with pytest.raises(ValueError, match="gitdir"):
            paths.main_checkout(tmp_path)

    def test_a_git_file_with_no_commondir_is_its_own_main_checkout(
        self, tmp_path: Path
    ) -> None:
        # A repository with a separate git directory, which is not a worktree.
        (tmp_path / "gitdir").mkdir()
        (tmp_path / ".git").write_text(f"gitdir: {tmp_path / 'gitdir'}", encoding="utf-8")
        assert paths.main_checkout(tmp_path) == tmp_path


@needs_git
class TestNothingIsWrittenIntoTheWorktree:
    def test_reading_the_old_archive_creates_no_file_or_link_in_the_worktree(
        self, tmp_path: Path
    ) -> None:
        _main, worktree = _repository_with_worktree(tmp_path)
        before = sorted(p for p in worktree.rglob("*") if ".git" not in p.parts)
        Archive(paths.old_archive_root(worktree, environ={})).entries()
        after = sorted(p for p in worktree.rglob("*") if ".git" not in p.parts)
        assert before == after
        assert not any(p.is_symlink() for p in after)

    def test_removing_the_worktree_leaves_archive_old_intact(self, tmp_path: Path) -> None:
        main, worktree = _repository_with_worktree(tmp_path)
        old = paths.old_archive_root(worktree, environ={})
        before = _files(old)
        _git(main, "worktree", "remove", str(worktree))
        assert not worktree.exists()
        assert _files(old) == before
        assert len(before) == 2


class TestTheLabelSaysWhichArchive:
    @pytest.mark.parametrize("label", ["O1.81", "O2.41", "O1.561a", "2021-04-02", "2023-02-11a"])
    def test_a_build_from_before_the_renumbering(self, label: str) -> None:
        assert before_renumbering(label)

    @pytest.mark.parametrize("label", ["1.00", "1.19b", "2025-11-06", "2026-01-02", "latest"])
    def test_a_build_from_after_it_or_no_label_at_all(self, label: str) -> None:
        assert not before_renumbering(label)

    def test_an_old_label_is_looked_up_in_the_old_archive_alone(self, tmp_path: Path) -> None:
        archive, old = Archive(tmp_path / "archive"), Archive(tmp_path / "archive-old")
        assert archive_for(archive, "O1.81", old) is old
        assert archive_for(archive, "1.19", old) is archive

    def test_a_scratch_archive_with_no_old_one_given_is_the_only_one_asked(
        self, tmp_path: Path
    ) -> None:
        archive = Archive(tmp_path / "archive")
        assert archive_for(archive, "O1.81") is archive

    def test_the_project_s_archive_routes_to_archive_old(self) -> None:
        assert archive_for(Archive(), "O1.81").root == paths.OLD_ARCHIVE_ROOT

    def test_an_old_label_reads_the_old_archive_s_bundle(self, tmp_path: Path) -> None:
        archive, old = Archive(tmp_path / "archive"), Archive(tmp_path / "archive-old")
        _capture(archive, "a" * 64, "1.19", b"// 1.19")
        _capture(old, "b" * 64, "O1.81", b"// O1.81")
        resolved = bundle_for(archive, "O1.81", old=old)
        assert resolved.source is not None
        assert resolved.source.data == b"// O1.81"
        assert not resolved.fell_back
        assert bundle_for(archive, "1.19", old=old).source.data == b"// 1.19"  # type: ignore[union-attr]

    def test_an_old_label_does_not_fall_back_to_the_newer_archive(
        self, tmp_path: Path
    ) -> None:
        archive, old = Archive(tmp_path / "archive"), Archive(tmp_path / "archive-old")
        _capture(archive, "a" * 64, "O2.28", b"// stray")
        from idleonwikibot.core.cli.resolve import resolve

        found, resolution = resolve(archive, "O2.28", old)
        assert found is None
        assert str(old.root) in resolution.fell_back

    def test_sections_for_an_old_label_point_at_this_checkout_s_sections(
        self, tmp_path: Path
    ) -> None:
        archive, old = Archive(tmp_path / "archive"), Archive(tmp_path / "archive-old")
        _capture(old, "b" * 64, "O1.81", b"// O1.81")
        with pytest.raises(NotExtracted, match="O1.81 is captured"):
            sections_for(archive, "O1.81", tmp_path / "sections", old=old)


class TestExtractReadsTheCapturesOwnPak:
    def test_the_archived_pak_when_there_is_one(self, tmp_path: Path) -> None:
        archive, old = Archive(tmp_path / "archive"), Archive(tmp_path / "archive-old")
        _capture(old, "b" * 64, "O1.81", b"// O1.81")
        old.store_pak("b" * 64, b"pak")
        resolved = bundle_for(archive, "O1.81", old=old)
        assert _archived_pak(resolved) == old.pak_path("b" * 64)

    def test_none_when_the_capture_has_no_pak(self, tmp_path: Path) -> None:
        archive = Archive(tmp_path / "archive")
        _capture(archive, "a" * 64, "1.19", b"// 1.19")
        assert _archived_pak(bundle_for(archive, "1.19")) is None


class TestSweepRefusesInAWorktree:
    def test_the_main_checkout_is_not_refused(self, tmp_path: Path) -> None:
        assert sweep_cli.worktree_refusal(tmp_path) is None

    @needs_git
    def test_a_worktree_is_refused_naming_the_main_checkout(self, tmp_path: Path) -> None:
        main, worktree = _repository_with_worktree(tmp_path)
        refusal = sweep_cli.worktree_refusal(worktree)
        assert refusal is not None
        assert str(main.resolve()) in refusal

    @needs_git
    @pytest.mark.parametrize("flags", [[], ["--names-only"], ["--dry-run", "--names-only"]])
    def test_a_sweep_that_writes_refuses_before_anything_else(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
        flags: list[str],
    ) -> None:
        _main, worktree = _repository_with_worktree(tmp_path)
        monkeypatch.setattr(sweep_cli, "REPO_ROOT", worktree)
        args = build_parser().parse_args(
            ["sweep", *flags, "--list", str(tmp_path / "absent.md")]
        )
        assert sweep_cli.run(args) == 2
        assert "lives only in the main checkout" in capsys.readouterr().err

    @needs_git
    def test_a_dry_run_is_not_refused(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        _main, worktree = _repository_with_worktree(tmp_path)
        monkeypatch.setattr(sweep_cli, "REPO_ROOT", worktree)
        listing = tmp_path / "list.md"
        listing.write_text("", encoding="utf-8")
        # A capture the naming pass would rename, so a pass that ran would say so.
        Archive(tmp_path / "b").register(
            VersionEntry(
                sha256="c" * 64,
                label="O1.81",
                captured="2026-01-01",
                directory="c" * 12,
                manifest="1",
            )
        )
        args = build_parser().parse_args(
            [
                "sweep",
                "--dry-run",
                "--list",
                str(listing),
                "--archive-root",
                str(tmp_path / "a"),
                "--old-archive-root",
                str(tmp_path / "b"),
            ]
        )
        assert sweep_cli.run(args) == 0
        out, err = capsys.readouterr()
        assert "main checkout" not in err
        assert "Nothing to fetch" in out
        assert "Naming" not in out
        assert not (tmp_path / "b" / "versions.toml").exists()


class TestExportIsTolerantOfOldBuilds:
    @pytest.mark.parametrize(
        ("label", "flags", "tolerant"),
        [
            ("O1.81", [], True),
            ("2021-04-02", [], True),
            ("O1.81", ["--strict"], False),
            ("1.19", [], False),
        ],
    )
    def test_tolerance_follows_the_label(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        label: str,
        flags: list[str],
        tolerant: bool,
    ) -> None:
        from idleonwikibot.core.cli import export as export_cli
        from idleonwikibot.core.cli.resolve import Resolution
        from idleonwikibot.core.export.run import ExportSummary

        asked: dict[str, object] = {}
        (tmp_path / label).mkdir()

        def fake_export_all(*_args: object, **kwargs: object) -> ExportSummary:
            asked.update(kwargs)
            return ExportSummary(root=tmp_path, failed={"SomeRepo": "KeyError: x"})

        monkeypatch.setattr(
            export_cli,
            "sections_for",
            lambda *_a, **_k: (tmp_path / label, Resolution(label=label)),
        )
        monkeypatch.setattr(export_cli, "export_all", fake_export_all)
        args = build_parser().parse_args(
            ["export", "--version", label, "--sections-root", str(tmp_path), *flags]
        )
        assert export_cli.run_export(args) == 0
        assert asked["tolerant"] is tolerant
