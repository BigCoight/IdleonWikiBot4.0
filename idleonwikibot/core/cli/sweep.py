"""``sweep`` -- fetch the depot's history, capture it, then name it.

The long one. The whole list is 219 default-branch manifests, at about 157 MB
of downloading and several minutes of work each, so everything here is built to
be stopped and started again: each build is captured before the next is
fetched, the archive records the manifest each capture came from, and a second
run skips what the first already got.

Naming happens once at the end, over the whole run -- see :mod:`store.sweep` for
why a label cannot be decided one build at a time.

A sweep writes `archive-old/`, which exists only in the main checkout, so it
refuses to run from a worktree. ``--dry-run`` writes nothing and runs anywhere.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import time
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.export.run import export_all
from idleonwikibot.core.extract.pak import Pak, PakError, load_pak
from idleonwikibot.core.extract.runner import extract_bundle
from idleonwikibot.core.extract.source import (
    BundleSource,
    GameInstall,
    GameNotFound,
    load_bundle,
)
from idleonwikibot.core.logic.markdown import write_all
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import GameInputs, capture
from idleonwikibot.core.store.recover import (
    APP,
    DEPOT,
    STEAM_USER_VAR,
    find_steamcmd,
    steam_username,
    steamcmd_argv,
)
from idleonwikibot.core.store.stated_version import SECTION, stated_version
from idleonwikibot.core.store.steps import render, seed
from idleonwikibot.core.store.sweep import (
    RENUMBERED,
    SWEEP_YEARS,
    Published,
    SweepReport,
    Swept,
    assign_labels,
    parse_list,
    plan,
    plan_renames,
)
from idleonwikibot.core.store.update import (
    ARCHIVE,
    EXTRACT,
    FACTS,
    build_steps,
    run_update,
)
from idleonwikibot.core.store.update_state import Build, UpdateResult
from idleonwikibot.core.store.versions import VersionLabel, VersionTable
from idleonwikibot.paths import OLD_ARCHIVE_ROOT, REPO_ROOT, main_checkout
from idleonwikibot.repos._core.version import Version

#: The hand-transcribed manifest list. SteamDB serves 403 to a fetch and a
#: browser attempt crashed the client, so the list is a paste kept in the repo.
LIST = Path("docs/steam-manifests.md")

#: Where a build the list does not mention is sorted. Last, not first: it
#: cannot take a letter off a build whose date is known.
_LAST = datetime.max.replace(tzinfo=UTC)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    sweep = subcommands.add_parser(
        "sweep",
        help="Fetch every build in a window, capture it, and name the run.",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sweep.add_argument(
        "--years",
        type=int,
        default=SWEEP_YEARS,
        help="Bound the run to this many years, for a short one. By default "
        "the run takes every manifest the list holds.",
    )
    sweep.add_argument(
        "--username",
        help=f"The Steam account steamcmd logs in as. Defaults to "
        f"${STEAM_USER_VAR}, so it need not be typed or stored here.",
    )
    sweep.add_argument("--steamcmd", help="Where steamcmd.exe is, if not conventional.")
    sweep.add_argument(
        "--list", type=Path, default=LIST, help=f"The manifest list. Default {LIST}."
    )
    sweep.add_argument(
        "--dry-run",
        action="store_true",
        help="Say what is in range and stop. Costs nothing and is the sensible "
        "thing to run first.",
    )
    sweep.add_argument(
        "--limit",
        type=int,
        help="Stop after this many builds. For trying the machinery on one.",
    )
    sweep.add_argument(
        "--keep-depots",
        action="store_true",
        help="Leave each 157 MB download in place. Off by default: the archive "
        "keeps the bundle and the pak, which is everything the pipeline reads, "
        "and the manifest id makes the depot re-fetchable.",
    )
    sweep.add_argument(
        "--betas", action="store_true", help="Include beta-branch manifests."
    )
    sweep.add_argument(
        "--names-only",
        action="store_true",
        help="Skip fetching and name what the archive already holds. The second "
        "pass on its own, for when a run was interrupted after capturing.",
    )
    sweep.add_argument(
        "--old-archive-root",
        type=Path,
        default=OLD_ARCHIVE_ROOT,
        help="Where a build published before the renumbering of 6 November 2025 "
        "is filed: a local copy, never committed. Every other build goes to "
        "--archive-root. A manifest either one holds is not fetched again.",
    )
    sweep.add_argument(
        "--version-table",
        type=Path,
        help="The label table to name the run in. Defaults to the archive's own: "
        "the repository's table for the repository's archive, a table beside "
        "any other. Give it when the code runs from one checkout and the archive "
        "lives in another.",
    )
    add_exported_root(sweep)
    add_archive_root(sweep)
    add_common(sweep)
    sweep.set_defaults(handler=run)


def worktree_refusal(checkout: Path) -> str | None:
    """Why a sweep that writes may not run from `checkout`, or None when it may.

    A worktree is refused, naming the main checkout to run from: `archive-old/`
    lives only there, and a copy filed inside a worktree is deleted, unasked,
    when the worktree is removed.
    """
    main = main_checkout(checkout)
    if main == checkout:
        return None
    return (
        f"sweep writes archive-old/, which lives only in the main checkout, and "
        f"this is the worktree at {checkout}.\n"
        f"Run it from {main}. `--dry-run` writes nothing and runs here."
    )


def run(args: argparse.Namespace) -> int:
    refusal = worktree_refusal(REPO_ROOT)
    if refusal is not None and (args.names_only or not args.dry_run):
        return fail(refusal)
    archive = Archive(
        args.archive_root,
        None if args.version_table is None else VersionTable(args.version_table),
    )
    old = Archive(args.old_archive_root)
    if args.names_only:
        return _name_both(archive, old, args, gaps=0)

    if not args.list.is_file():
        return fail(f"no manifest list at {args.list}")
    held = frozenset({*_manifests(archive).values(), *_manifests(old).values()})
    wanted = plan(
        parse_list(args.list.read_text(encoding="utf-8")),
        years=args.years,
        already=held,
        betas=args.betas,
    )
    if args.limit is not None:
        wanted = wanted[: args.limit]
    if not wanted:
        print("Nothing to fetch: the archive already holds every manifest in range.")
        if refusal is not None:
            # A dry run in a worktree. Naming writes the label tables, the old
            # archive's among them, so it is left to the main checkout.
            return 0
        return _name_both(archive, old, args, gaps=0)

    print(f"{len(wanted)} manifest(s) in range, newest first.")
    print(f"  {wanted[0].when.date()} back to {wanted[-1].when.date()}")
    print(f"  At most ~{len(wanted) * 157 / 1024:.1f} GB of downloading.")
    if held:
        print(f"  {len(held)} already held and skipped.")
    if args.dry_run:
        print()
        for one in wanted:
            print(f"  {one.when:%Y-%m-%d %H:%M}  {one.gid}")
        return 0

    # Checked after the plan, not before it. A dry run costs nothing, is the
    # sensible thing to run first, and has no business demanding an account.
    steamcmd = find_steamcmd(args.steamcmd)
    if steamcmd is None:
        return fail("steamcmd was not found. `recover --run` explains how to get it.")
    username = steam_username(args.username)
    if not username:
        return fail(
            f"No Steam account name. Pass --username, or set ${STEAM_USER_VAR} "
            f"once so it need not be typed:\n"
            f"    $env:{STEAM_USER_VAR} = '<your-steam-account>'\n"
            f"There is no password argument and never will be: steamcmd uses "
            f"the session your own login cached."
        )

    report = SweepReport(skipped=len(held))
    for position, published in enumerate(wanted, start=1):
        print()
        print(
            f"[{position}/{len(wanted)}] {published.when:%Y-%m-%d %H:%M}  {published.gid}"
        )
        _one(
            filed_in(published, archive, old), args, steamcmd, username, published, report
        )

    print()
    print(report.render())
    named = _name_both(archive, old, args, gaps=len(report.gaps))
    _update_swept(archive, args, report)
    return named


def _update_swept(archive: Archive, args: argparse.Namespace, report: SweepReport) -> None:
    """Run the rest of each swept build's update, once it has its name.

    The same steps `update` runs, so a build the install skipped gets its
    changelog, report, pictures and checklist too. Only builds filed in
    ``archive/``: the old archive's are local and never compared. The sweep has
    extracted and filed each one already, so those steps are recorded finished.
    """
    found = [entry for one in report.fetched if (entry := archive.find(one.sha256)) is not None]
    order = {entry.label: position for position, entry in enumerate(archive.in_build_order())}
    for entry in sorted(found, key=lambda one: order.get(one.label, -1)):
        print()
        print(f"updating {entry.label}")
        source = BundleSource(
            data=archive.read_bundle(entry.sha256), origin=str(archive.bundle_path(entry.sha256)),
            sha256=entry.sha256, build_id=entry.steam_build,
        )
        build = Build(
            label=entry.label, archive=archive, sections_root=args.sections_root,
            exported_root=args.exported_root, source=source, pak=None, result=UpdateResult(source=source),
        )
        seed(build_steps(build), build.folder, (EXTRACT, FACTS, ARCHIVE), "by sweep")
        result = run_update(entry.label, archive, args.sections_root, args.exported_root)
        for line in render(result.steps):
            print(line)


def filed_in(published: Published, archive: Archive, old: Archive) -> Archive:
    """Where a build is captured: `old` if published before the renumbering."""
    return old if published.when < RENUMBERED else archive


def _name_both(
    archive: Archive, old: Archive, args: argparse.Namespace, gaps: int
) -> int:
    """Name each archive in its own table.

    Nothing is counted across them: an old-series release carries an `O` and a
    silent build a date, so no label of one can be a letter of the other's.
    """
    for one in (old, archive):
        if one.entries():
            print()
            print(f"In {one.root}:")
            _name(one, args, gaps)
    return 0


def _one(
    archive: Archive,
    args: argparse.Namespace,
    steamcmd: str,
    username: str,
    published: Published,
    report: SweepReport,
) -> None:
    """Fetch, extract, export and capture one build. Never raises.

    A run is hours long and unattended, so one build that will not come back
    must not end it -- the failure is recorded and the sweep goes on. What is
    lost is the letter counting after that point, which the report says.

    Long because it is the whole of what a sweep does to one build, in order,
    inside the one `try/finally` that exists so any stage may fail without
    ending the run. Splitting the middle out would put half a sweep in another
    function and leave the reader unable to see which stages that `except`
    covers, which is the only thing making an unattended run safe.
    """
    started = time.monotonic()
    depot = _fetch(steamcmd, username, published.gid)
    if depot is None:
        print("    could not fetch -- Valve has pruned it")
        report.gaps.append(published.gid)
        return

    try:
        source = load_bundle(depot / "resources" / "app.asar", None)
        short = source.short_hash
        print(f"    {short}  extracting")
        pak = _pak_in(depot)
        extract_bundle(source, short, args.sections_root, pak=pak)
        stated = _stated(args.sections_root, short)

        # Export and decipher are allowed to fail without costing the build.
        # The repositories are written against the game as it is now and a
        # five-year-old build is a different game -- `MonsterMapRepo` raised
        # IndexError on 2025-12-26's data, which is a fact about that build and
        # not a reason to lose it. The bundle and the pak cannot be derived
        # again; the repositories can, once somebody fixes the repository.
        missing = []
        if not _try("exporting", lambda: _export(args, short)):
            missing.append("repositories")
        # The rules matter more than most of it: `logic-diff` and `changelog`
        # compare saved rules rather than re-reading a bundle, so a capture
        # without them can never be compared to anything.
        if not _try("deciphering", lambda: _decipher(args, short, source.data)):
            missing.append("rules")
        if missing:
            report.incomplete.append(published.gid)

        result = capture(
            archive,
            label=None,
            version=short,
            sections_root=args.sections_root,
            exported_root=args.exported_root,
            # The bundle always: a build with no pak (every Z.js) still has one,
            # and it is the part nothing can make again.
            inputs=GameInputs(bundle=source.data, pak=pak),
            manifest_id=published.gid,
        )
        report.fetched.append(
            Swept(published.gid, source.sha256, result.stated, published.when)
        )
        short_of = f", without {' or '.join(missing)}" if missing else ""
        print(
            f"    captured in {time.monotonic() - started:.0f}s, "
            f"states {stated or 'no version'}{short_of}"
        )
    except Exception as error:  # noqa: BLE001 - see below
        # Deliberately everything. This runs the whole pipeline against builds
        # up to five years old, and any part of it can meet data it was never
        # written for -- the failure that proved it was an IndexError deep in a
        # repository, which the previous list of five exception types did not
        # name and could not have. A run is hours long and unattended; the
        # promise that one bad build does not end it has to be kept against
        # what actually happens rather than against what was foreseen.
        print(f"    kept nothing: {type(error).__name__}: {error}")
        report.failed.append(published.gid)
    finally:
        if not args.keep_depots and depot.is_dir():
            shutil.rmtree(depot, ignore_errors=True)


def _export(args: argparse.Namespace, short: str) -> None:
    summary = export_all(
        Version(short, args.sections_root, strict=False),
        args.exported_root / short,
        tolerant=True,
    )
    print(
        f"      {len(summary.built)} built, {len(summary.absent)} absent, "
        f"{len(summary.failed)} failed"
    )


def _decipher(args: argparse.Namespace, short: str, source: bytes) -> None:
    write_all(short, args.exported_root / short / "logic", Decipherer(short, source))


def _try(what: str, step: Callable[[], None]) -> bool:
    """Run one step of a build, and say whether it worked rather than raising.

    The steps either side of it are worth doing even when this one fails, and
    the capture is worth taking without it.
    """
    print(f"    {what}")
    try:
        step()
    except Exception as error:  # noqa: BLE001 - see _one
        print(f"      failed: {type(error).__name__}: {error}")
        return False
    return True


def _stated(sections_root: Path, version: str) -> str | None:
    """What a freshly extracted build says its release is.

    Read off `RANDOlist` in `sections/`, which is where it has just been
    written and the only place it exists before a capture is taken.
    """
    path = sections_root / version / f"{SECTION}.json"
    if not generated_files.exists(path):
        return None
    try:
        return stated_version(json.loads(generated_files.read_bytes(path)))
    except (OSError, ValueError):
        return None


def _fetch(steamcmd: str, username: str, gid: str) -> Path | None:
    """Ask steamcmd for one depot, and say where it landed, or None."""
    argv = steamcmd_argv(gid, username, steamcmd)
    completed = subprocess.run(argv, check=False, capture_output=True, text=True)
    landing = (
        Path(steamcmd).parent / "steamapps" / "content" / f"app_{APP}" / f"depot_{DEPOT}"
    )
    if completed.returncode != 0 or not landing.is_dir():
        return None
    # Moved out of the way at once: steamcmd downloads every depot to the same
    # path, so the next build would land on top of this one.
    kept = landing.with_name(f"{landing.name}_{gid}")
    if kept.is_dir():
        shutil.rmtree(kept, ignore_errors=True)
    landing.rename(kept)
    return kept


def _pak_in(depot: Path) -> Pak | None:
    """The packed asset blob inside a downloaded depot's asar.

    Its absence costs the readable names of sprite files and nothing else, so a
    depot without one is extracted anyway rather than skipped.
    """
    install = GameInstall(directory=depot, build_id=None, last_updated=None)
    try:
        return load_pak(game=install)
    except (PakError, GameNotFound, OSError):
        return None


def _name(archive: Archive, args: argparse.Namespace, gaps: int) -> int:
    """The second pass: name every swept build, in publication order.

    Reads the archive rather than the run, so it works after an interrupted
    run and can be asked for on its own with ``--names-only``.
    """
    # Publication order, which is not capture order. `entries()` is ordered by
    # when the archive got each build -- a recovered 1.20 fetched today sits
    # after a 1.20b captured last week -- and the letters count through the
    # order the developer shipped in. The list is the authority on that.
    when = {
        one.gid: one.when
        for one in (
            parse_list(args.list.read_text(encoding="utf-8"))
            if args.list.is_file()
            else []
        )
    }
    manifests = _manifests(archive)
    held = [
        (manifests[one.sha256], one)
        for one in archive.entries()
        if one.sha256 in manifests
    ]
    unlisted = [one.short_hash for gid, one in held if gid not in when]
    builds = [
        Swept(gid, one.sha256, one.stated, when.get(gid))
        for gid, one in sorted(held, key=lambda pair: when.get(pair[0]) or _LAST)
    ]
    # Rows for captures the run cannot name -- no manifest -- keep their labels,
    # and the run counts its letters around them.
    taken = tuple(
        row.label for row in archive.versions.rows() if row.sha256 not in manifests
    )
    if not builds:
        print()
        print("Nothing to name: no capture records the manifest it came from.")
        return 0

    print()
    print(f"Naming {len(builds)} build(s) in publication order.")
    if unlisted:
        print(
            f"  {len(unlisted)} not in {args.list} and sorted last, so their "
            f"letters are guesses: {', '.join(unlisted)}"
        )
    for named in assign_labels(builds, gaps=gaps, taken=taken):
        if named.label is None:
            print(f"  {named.build.short}  -- states nothing, keeps its hash")
            continue
        displaced = archive.versions.assign(
            VersionLabel(named.build.sha256, named.label, None, named.build.gid)
        )
        # The naming pass goes straight to the table, so the signpost -- the
        # file whose name says which build a hash-named directory holds -- has
        # to be refreshed here too. Every build the run displaced gets one back
        # under its new name on its own turn through this loop.
        archive.signpost(named.build.sha256)
        note = f"  (taken from {', '.join(displaced)})" if displaced else ""
        print(f"  {named.build.short}  {named.label}{note}")
    if archive.versions.arrange(_published(archive, builds)):
        print(f"  {archive.versions.path.name} put in publication order")
    if gaps:
        print()
        print(
            f"{gaps} manifest(s) could not be fetched. A gap shifts every letter "
            f"after it, so check these names rather than trusting them."
        )
    _rename_generated(archive, args)
    return 0


def _published(archive: Archive, builds: list[Swept]) -> dict[str, datetime]:
    """sha256 -> when each build was published, for ordering the label table.

    A swept build's date is the list's. A build with no manifest but a Steam
    build id was captured by `update` from the install, which is the newest
    build there is, so its capture time stands in for its publication: 1.21
    and 1.22 have no manifest and are ordered by it.
    """
    when = {build.sha256: build.when for build in builds if build.when is not None}
    for entry in archive.entries():
        if entry.sha256 in when or entry.steam_build is None:
            continue
        when[entry.sha256] = datetime.fromisoformat(entry.captured).astimezone(UTC)
    return when


def _manifests(archive: Archive) -> dict[str, str]:
    """sha256 -> the manifest each capture came from, from either record.

    The register and the label table both record it, and a re-capture made
    before `capture` kept the old value wrote `null` into the register. Either
    one is enough to know a build is held and where it came from.
    """
    found = {
        row.sha256: row.manifest
        for row in archive.versions.rows()
        if row.manifest is not None
    }
    found.update(
        (one.sha256, one.manifest)
        for one in archive.entries()
        if one.manifest is not None
    )
    return found


#: Never renamed and never treated as a build's directory. `exported/latest/` is
#: the newest capture's data, committed and overwritten in place, and a `git
#: diff` on it is exactly what a patch changed.
KEPT = frozenset({"latest"})


def _rename_generated(archive: Archive, args: argparse.Namespace) -> None:
    """Name `sections/` and `exported/` after the builds they hold.

    Runs at the end of naming because that is when the names exist. Each
    directory is identified by the sha256 in its own `_manifest.json` rather
    than by what it is called -- a directory named `1.20a` held the build that
    is now `1.20b`, and going by the name would have renamed one over another.
    """
    labels = {
        one.sha256: one.label
        for one in archive.entries()
        if one.label and not one.label.startswith(one.sha256[:8])
    }
    present = _builds_in(args.sections_root)
    plan = plan_renames(present, labels)
    if not plan.moves and not plan.duplicates:
        return

    print()
    print(f"Naming the generated tree after {len(plan.moves)} build(s).")
    for root in (args.sections_root, args.exported_root):
        _apply(root, plan.moves)
    if plan.duplicates:
        print(
            f"  {len(plan.duplicates)} directory(ies) hold a build another "
            f"directory also holds, and keep their old names: "
            f"{', '.join(plan.duplicates)}"
        )
    if plan.unknown:
        print(f"  {len(plan.unknown)} not in the archive, left alone")


def _builds_in(root: Path) -> dict[str, str]:
    """Which build each directory holds, read from its own manifest."""
    found = {}
    for directory in sorted(p for p in root.iterdir() if p.is_dir()):
        if directory.name in KEPT:
            continue
        manifest = directory / "_manifest.json"
        if not generated_files.exists(manifest):
            continue
        try:
            sha = json.loads(generated_files.read_bytes(manifest)).get("sha256")
        except (OSError, ValueError):
            continue
        if sha:
            found[directory.name] = str(sha)
    return found


def _apply(root: Path, moves: tuple[tuple[str, str], ...]) -> None:
    """Rename in two passes, so a name one build is leaving can be taken by another.

    `1.20a` was held by the build that is now `1.20b` while the real `1.20a`
    waited under its hash. A single pass renames one onto the other.
    """
    staged = []
    for old, new in moves:
        source = root / old
        if not source.is_dir():
            continue
        holding = root / f"{old}.renaming"
        source.rename(holding)
        staged.append((holding, root / new))
    for holding, destination in staged:
        if destination.exists():
            print(f"  {destination.name} is occupied; {holding.name} left as it is")
            continue
        holding.rename(destination)
