"""Who may re-derive, when a capture is behind, and what happens to a stale entry.

Three things are pinned here, and each of them cost a reader a wrong number
before it was:

* **nothing re-derives that a command did not ask for.** Re-deriving is 144
  seconds and 124 MB per build, so a call reached by accident is not a slow
  path, it is a hang;
* **a capture is behind when either counter differs from what this code
  writes**, asked of this code and never of the other side of the pair;
* **an entry no run can serve is removed by the rule that identified it**, and
  never by deleting a directory whole.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path
from unittest import mock

import pytest

from idleonwikibot.core.store import rederive as module
from idleonwikibot.core.store import rederived_cache as cache
from idleonwikibot.core.store.archive import Archive, ArchivedVersion
from idleonwikibot.core.store.entry import UNSTAMPED, Artefact, VersionEntry
from idleonwikibot.core.store.fingerprint import code_digest
from idleonwikibot.core.store.rederive import behind, needs_rederiving, rederive
from idleonwikibot.core.store.rederived_cache import (
    CODE,
    STAMP,
    NotOurs,
    read,
    remove_superseded,
    superseded,
)
from idleonwikibot.core.store.release import format_version, renderer_version
from idleonwikibot.core.store.report import AT_THE_TIME, REDERIVED, Changelog
from idleonwikibot.core.store.update import UpdateResult
from idleonwikibot.paths import PACKAGE_ROOT

#: Every module allowed to start a re-derivation, and what asked for it.
#:
#: A comparison, and the `sprites` command for a capture whose sheets carry no
#: monster key, are what re-derive, and each of these is reached
#: by a command a person ran: `changelog` and `wiki-changes` are commands,
#: `store/update.py` is what `update` runs, and `store/report.py` rebuilds one
#: artefact a capture never held rather than reporting "no changes" for it.
#: `store/sprites.py` is reached by `sprites` alone and only when `AssetRepo`
#: rows predate `monster`. `store/rederive.py` is the module itself.
#:
#: **`core/app/views.py` is deliberately absent.** The app serves what is cached
#: and runs the real command through `app/runner.py` when it is not; a
#: re-derivation inside a request handler would hold none of the locks that one
#: holds.
MAY_REDERIVE = {
    "core/store/rederive.py",
    "core/store/rederive_early.py",
    "core/store/report.py",
    "core/store/sprites.py",
    "core/store/update.py",
    "core/cli/changelog.py",
    "core/cli/wiki.py",
}

#: The three calls that can put the pipeline over an archived bundle.
STARTS_ONE = {"rederive", "rederive_pair", "read_or_rederive"}


def _calls(path: Path) -> set[str]:
    """The bare function names called anywhere in one module."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {
        node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }


def test_nothing_rederives_unless_a_command_asked_for_a_comparison() -> None:
    # Re-deriving is the whole pipeline over 23.5 MB of JavaScript. A call
    # reached from anywhere but a comparison a person asked for is minutes of
    # silence in a command that had no reason to spend them -- and, in the app,
    # minutes spent inside a request handler that does not hold the run lock.
    found = {
        path.relative_to(PACKAGE_ROOT).as_posix()
        for path in PACKAGE_ROOT.rglob("*.py")
        if _calls(path) & STARTS_ONE
    }
    assert found == MAY_REDERIVE


def test_the_app_reads_the_cache_and_never_starts_a_pipeline() -> None:
    # The one that would be invisible: `views` importing `rederive` and calling
    # it on a page load reads as a fast path in review and takes 288 seconds in
    # a browser, inside a handler an `update` knows nothing about.
    assert not _calls(PACKAGE_ROOT / "core" / "app" / "views.py") & STARTS_ONE


# ----------------------------------------------------------------------
# behind: asked of this code, on both counters
# ----------------------------------------------------------------------


def entry_at(label: str, shape: int, renderer: int) -> VersionEntry:
    return VersionEntry(
        sha256=f"{label}-hash",
        captured="2026-09-06 00:00:00",
        directory=label,
        label=label,
        format_version=shape,
        renderer_version=renderer,
    )


def at_counters(monkeypatch: pytest.MonkeyPatch, shape: int, renderer: int) -> None:
    """Pin what this code claims to write, so the check is not the release's.

    Both modules, because they ask the same two questions of the same two
    functions: `rederive.behind` about a capture, `rederived_cache.stale` about
    what a previous run left on disk.
    """
    for where in (module, cache):
        monkeypatch.setattr(where, "format_version", lambda: shape)
        monkeypatch.setattr(where, "renderer_version", lambda: renderer)


def test_a_capture_at_both_current_counters_is_not_behind(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    at_counters(monkeypatch, shape=15, renderer=3)
    assert behind(entry_at("1.21", 15, 3)) is None


def test_a_capture_behind_on_either_counter_is_behind(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    at_counters(monkeypatch, shape=15, renderer=3)
    shape = behind(entry_at("1.20d", 12, 3))
    renderer = behind(entry_at("1.20d", 15, 2))
    assert shape is not None and "format 12" in shape and "format 15" in shape
    # The renderer alone moving is the expensive one: the archive stores the
    # deciphered logic as text, so 1.20b -> 1.20c came back with 247 changed
    # rules against a true 20. A check on the format alone misses all of it.
    assert renderer is not None and "renderer 2" in renderer
    assert "format" not in renderer


def test_an_unstamped_capture_is_behind(monkeypatch: pytest.MonkeyPatch) -> None:
    # Nobody knows what made it. Assuming it matches costs a reader a wrong
    # number; assuming it does not costs one rebuild, once.
    at_counters(monkeypatch, shape=15, renderer=3)
    why = behind(entry_at("1.18", UNSTAMPED, UNSTAMPED))
    assert why is not None and "unrecorded" in why


def test_two_captures_at_the_same_old_format_are_both_behind(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    # Asked of this code, never of the other side. 1.20 and 1.20d were both at
    # format 12: equal to each other, and both written by code months old. A
    # check against the other side calls that pair current and re-derives
    # nothing, which is how three readings of it disagreed in one afternoon.
    at_counters(monkeypatch, shape=15, renderer=3)
    archive = Archive(tmp_path / "archive")
    pair = []
    for label in ("1.20", "1.20d"):
        archive.record(entry_at(label, 12, 3))
        pair.append(archive.by_label(label))
    why = needs_rederiving(pair)
    assert why is not None and "1.20" in why and "1.20d" in why


# ----------------------------------------------------------------------
# the cache: read without building, and remove what cannot be served
# ----------------------------------------------------------------------


def with_archived_bundle(tmp_path: Path) -> tuple[Archive, VersionEntry]:
    """An archive holding one bundle, and the entry naming it."""
    archive = Archive(tmp_path / "archive")
    sha = "a" * 64
    archive.store_bundle(sha, b"var N = 1;")
    return archive, VersionEntry(
        sha256=sha, captured="2026-09-06", directory="a", label="1.21"
    )


def cache_entry(
    work: Path, made_by: VersionEntry | None, each: int = 8, code: str | None = None
) -> None:
    """Four artefacts in the cache, stamped by ``made_by`` or by nothing.

    The stamp records this checkout's code digest unless ``code`` names another.
    """
    work.mkdir(parents=True, exist_ok=True)
    for artefact in Artefact:
        (work / artefact.filename).write_text("x" * each, encoding="utf-8")
    if made_by is not None:
        stamp = {**made_by.to_json(), CODE: code or code_digest()}
        (work / STAMP).write_text(json.dumps(stamp), encoding="utf-8")


def no_pipeline(monkeypatch: pytest.MonkeyPatch) -> list[Path]:
    """Record which directories the pipeline was asked to build, and build none."""
    built: list[Path] = []

    def record(
        archive: Archive, entry: VersionEntry, work: Path, progress: object
    ) -> None:
        built.append(work)
        work.mkdir(parents=True, exist_ok=True)

    monkeypatch.setattr(module, "_run_pipeline", record)
    return built


def test_reading_the_cache_returns_nothing_rather_than_building_one(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The whole reason this half exists: a caller that cannot spend 144 seconds
    # must not be able to start them by asking a question.
    at_counters(monkeypatch, shape=15, renderer=3)
    built = no_pipeline(monkeypatch)
    archive, entry = with_archived_bundle(tmp_path)
    assert read(archive, entry, tmp_path / "cache") is None
    assert built == []


def test_reading_the_cache_refuses_what_the_pipeline_would_have_rejected(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # One rule, read the same way by both. A reader served here what `rederive`
    # would have rebuilt is served the older renderer's text on the one page
    # that exists to keep it out.
    at_counters(monkeypatch, shape=15, renderer=3)
    archive, entry = with_archived_bundle(tmp_path)
    cache_entry(tmp_path / "cache" / entry.short_hash, entry_at("1.21", 15, 2))
    assert read(archive, entry, tmp_path / "cache") is None


def test_a_superseded_entry_is_removed_by_the_run_that_replaces_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Kept instead, it is 116 MB of a rebuild nobody will ask for, counted
    # again on every listing. Nine entries at 1,008.8 MB was seven of them.
    at_counters(monkeypatch, shape=15, renderer=3)
    no_pipeline(monkeypatch)
    archive, entry = with_archived_bundle(tmp_path)
    work = tmp_path / "cache" / entry.short_hash
    cache_entry(work, entry_at("1.21", 12, 3))
    (work / "exported").mkdir()
    (work / "exported" / "leftover.json").write_text("{}", encoding="utf-8")
    said: list[str] = []

    rederive(archive, entry, tmp_path / "cache", said.append)

    # The pipeline's own working directories go with it, not only the four
    # artefacts: rebuilding into a half-cleared entry leaves the old run's
    # files sitting under the new run's stamp.
    assert not (work / "exported").exists()
    assert "removed 6 files" in " ".join(said)


def test_removing_an_entry_never_deletes_a_directory_whole(tmp_path: Path) -> None:
    # A junction followed out of a throwaway worktree by a recursive delete is
    # how this archive was destroyed once already. Nothing here recurses into
    # a link; it stops instead, and says what it found.
    source = tmp_path / "elsewhere"
    source.mkdir()
    (source / "precious.json").write_text("{}", encoding="utf-8")
    work = tmp_path / "cache" / "aaaaaaaaaaaa"
    cache_entry(work, None)
    try:
        (work / "linked").symlink_to(source, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("this platform will not make a link without elevation")

    with pytest.raises(NotOurs):
        remove_superseded(tmp_path / "cache")
    assert (source / "precious.json").is_file()


def test_pruning_removes_what_no_run_can_serve_and_leaves_the_rest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    at_counters(monkeypatch, shape=15, renderer=3)
    root = tmp_path / "cache"
    cache_entry(root / "current0000", entry_at("1.21", 15, 3), each=4)
    cache_entry(root / "oldshape000", entry_at("1.20d", 12, 3), each=4)
    cache_entry(root / "oldrender00", entry_at("1.20c", 15, 2), each=4)
    cache_entry(root / "unstamped00", None, each=4)
    assert len(superseded(root)) == 3

    gone = remove_superseded(root)

    assert sorted(gone.entries) == ["oldrender00", "oldshape000", "unstamped00"]
    # Four artefacts each, and a stamp beside two of the three.
    assert gone.files == 3 * 4 + 2
    assert [one.name for one in sorted(root.iterdir())] == ["current0000"]


def test_pruning_re_derives_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Removing is not re-deriving: no bundle is read and no pipeline runs. A
    # prune that rebuilt what it removed would be the sweep this refuses.
    at_counters(monkeypatch, shape=15, renderer=3)
    built = no_pipeline(monkeypatch)
    root = tmp_path / "cache"
    cache_entry(root / "oldshape000", entry_at("1.20d", 12, 3))
    remove_superseded(root)
    assert built == []


def test_a_link_in_a_cache_entry_stops_the_removal(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The same refusal as above, run on every platform: making a real link is
    # an elevated operation on Windows, and what is pinned here is that a link
    # is refused rather than how the filesystem reports one.
    work = tmp_path / "cache" / "aaaaaaaaaaaa"
    cache_entry(work, None)
    linked = work / Artefact.DATA.filename
    reports = Path.is_symlink
    monkeypatch.setattr(
        Path, "is_symlink", lambda self: self == linked or reports(self)
    )

    with pytest.raises(NotOurs, match="is a link"):
        remove_superseded(tmp_path / "cache")

    assert linked.is_file()


# ----------------------------------------------------------------------
# `update`: the one comparison nobody asks for a second time
# ----------------------------------------------------------------------


def update_archive(tmp_path: Path, previous: int, current: int) -> Archive:
    """Two captures in build order, at the given format versions."""
    archive = Archive(tmp_path / "archive")
    for label, shape, day in (("1.20d", previous, 1), ("1.21", current, 2)):
        entry = VersionEntry(
            sha256=f"{label}-hash",
            captured=f"2026-09-0{day} 00:00:00",
            directory=label,
            label=label,
            format_version=shape,
            renderer_version=3,
            steam_build=str(day),
        )
        archive.record(entry)
        directory = archive.directory(entry)
        directory.mkdir(parents=True, exist_ok=True)
        # The smallest each comparison will read. What is compared is not the
        # subject here -- which question the report answers is.
        payloads = {
            Artefact.MANIFEST: json.dumps({"version": label, "sections": []}),
            Artefact.ASSETS: "[]",
            Artefact.RULES: "{}",
            Artefact.DATA: "{}",
        }
        for artefact in Artefact:
            (directory / artefact.filename).write_text(
                payloads[artefact], encoding="utf-8"
            )
    return archive


def run_compare(
    archive: Archive,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    at_the_time: bool = False,
) -> tuple[Changelog, list[str], list[str]]:
    """`update`'s comparison step, with the pipeline and the page writers stubbed."""
    from idleonwikibot.core.store import update as store_update

    rederived: list[str] = []

    def instead(
        archive: Archive,
        versions: tuple[ArchivedVersion, ArchivedVersion],
        *args: object,
        **kwargs: object,
    ) -> tuple[ArchivedVersion, ArchivedVersion]:
        rederived.extend(one.label for one in versions)
        return versions

    monkeypatch.setattr(store_update, "rederive_pair", instead)
    monkeypatch.setattr(store_update, "write_markdown", lambda *a: tmp_path / "page.md")
    monkeypatch.setattr(store_update, "write_new", lambda *a: None)
    monkeypatch.setattr(store_update, "_wiki_pages", lambda *a: (tmp_path, []))
    result = UpdateResult(
        source=mock.Mock(sha256="1.21-hash", short_hash="1.21-hash", origin="x")
    )
    said: list[str] = []
    store_update._compare(
        archive,
        "1.21",
        tmp_path / "sections",
        tmp_path / "exported",
        result,
        at_the_time,
        said.append,
    )
    assert result.changelog is not None
    return result.changelog, rederived, said


def test_update_rederives_an_older_format_predecessor_rather_than_warning(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # This is the comparison nobody runs twice: it is written on patch day,
    # published as that build's changelog and its wiki pages, and read as what
    # the patch brought. 1.21 against 1.20d was format 15 against 12, and the
    # document it wrote named its own defect and printed the remedy under it.
    at_counters(monkeypatch, shape=15, renderer=3)
    archive = update_archive(tmp_path, previous=12, current=15)

    changelog, rederived, said = run_compare(archive, tmp_path, monkeypatch)

    assert rederived == ["1.20d", "1.21"]
    assert changelog.rederived
    assert changelog.format_warning() is None
    assert any("format 12" in line for line in said)


def test_update_re_derives_nothing_when_both_sides_are_this_codes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A pair already at the current counters is not re-derived at all, which is
    # what the counters are for. Rebuilding it would spend 288 seconds of patch
    # day to arrive at the artefacts already on disk.
    at_counters(monkeypatch, shape=15, renderer=3)
    archive = update_archive(tmp_path, previous=15, current=15)

    changelog, rederived, _said = run_compare(archive, tmp_path, monkeypatch)

    assert rederived == []
    assert not changelog.rederived


def test_update_asked_for_at_the_time_says_what_that_costs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Both modes survive, and the one that is not the game's still says so. A
    # report that answers the other question without naming it is how this
    # project's own model changes got read as a patch's.
    at_counters(monkeypatch, shape=15, renderer=3)
    archive = update_archive(tmp_path, previous=12, current=15)

    changelog, rederived, _said = run_compare(
        archive, tmp_path, monkeypatch, at_the_time=True
    )

    assert rederived == []
    assert not changelog.rederived
    warning = changelog.format_warning()
    assert warning is not None
    assert "format version 12 against 15" in warning
    # The half of the old caution that was right. The half that goes is the
    # command it used to print instead of running.
    assert "python -m idleonwikibot" not in warning


# ----------------------------------------------------------------------
# the app: serve the cache, or build the comparison on the page
# ----------------------------------------------------------------------


def test_the_app_asks_for_a_build_rather_than_drawing_an_at_the_time_comparison(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The app showed `1.20d -> 1.21` with our own format 12-against-15 counted
    # as the game's and nothing on the page saying so. It now builds the
    # comparison that was opened, and the page says why it is waiting.
    from idleonwikibot.core.app import views

    at_counters(monkeypatch, shape=15, renderer=3)
    monkeypatch.setattr(views, "read_pair", lambda *a, **k: None)
    archive = update_archive(tmp_path, previous=12, current=15)

    with pytest.raises(views.NeedsRederiving) as raised:
        views.comparable(archive, "1.20d", "1.21")

    pending = raised.value.pending
    assert (pending.old_label, pending.new_label) == ("1.20d", "1.21")
    assert "format 12" in pending.why
    # Shown as a wait a person can decide about. A page that says "a moment"
    # and takes five minutes reads as one that has hung.
    assert pending.seconds > 60


def test_the_app_serves_a_cached_re_derivation_and_names_the_mode(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The cache is the difference between 0.003 seconds and 288. Once an entry
    # exists the page is as fast as it ever was, and re-derived.
    from idleonwikibot.core.app import views

    at_counters(monkeypatch, shape=15, renderer=3)
    archive = update_archive(tmp_path, previous=12, current=15)
    pair = (archive.by_label("1.20d"), archive.by_label("1.21"))
    monkeypatch.setattr(views, "read_pair", lambda *a, **k: pair)

    old, new, mode = views.comparable(archive, "1.20d", "1.21")

    assert (old.label, new.label) == ("1.20d", "1.21")
    assert mode == REDERIVED


def test_a_pair_this_code_wrote_is_served_without_the_cache_being_asked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Nothing to re-derive, so nothing is looked for. A cache miss here would
    # send a reader to a five-minute page to rebuild the artefacts already on
    # disk beside the capture.
    from idleonwikibot.core.app import views

    at_counters(monkeypatch, shape=15, renderer=3)
    asked: list[object] = []
    def remember(*args: object, **kwargs: object) -> None:
        asked.append(args)
        return

    monkeypatch.setattr(views, "read_pair", remember)
    archive = update_archive(tmp_path, previous=15, current=15)

    _old, _new, mode = views.comparable(archive, "1.20d", "1.21")

    assert mode == AT_THE_TIME
    assert asked == []


def test_the_page_that_waits_runs_a_command_the_runner_accepts() -> None:
    # The page posts to `/run` rather than re-deriving in the request handler,
    # so what the app runs is what you would have typed and it holds the
    # one-run-at-a-time lock. A field the parser does not have would be an
    # `ArgumentError` at the moment somebody opened a changelog.
    from idleonwikibot.core.app import commands, runner

    page = (PACKAGE_ROOT / "core" / "app" / "templates" / "rederiving.html").read_text(
        encoding="utf-8"
    )
    assert 'command: "changelog"' in page
    assert 'no_markdown: "on"' in page

    argv = runner.argv_for(
        commands.find("changelog"),
        {"command": "changelog", "old": "1.20d", "new": "1.21", "no_markdown": "on"},
    )
    assert argv[1:] == ["-m", "idleonwikibot", "changelog", "1.20d", "1.21", "--no-markdown"]
    # No typed confirmation: it writes under `generated/`, which two commands
    # rebuild. A page that had to be confirmed would not be one that waits.
    assert commands.find("changelog").tier.value == "writes-generated"


def test_an_entry_derived_by_other_code_is_stale(tmp_path: Path) -> None:
    # Format and renderer alone let a capture derived by older models be served
    # as the game's (198 changelog tables against a true 45).
    work = tmp_path / "othercode00"
    cache_entry(work, entry_at("1.21", format_version(), renderer_version()), code="0" * 64)
    assert "other code" in (cache.stale(work) or "")
    cache_entry(work, entry_at("1.21", format_version(), renderer_version()))
    assert cache.stale(work) is None
