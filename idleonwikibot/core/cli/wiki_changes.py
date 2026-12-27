"""``wiki-changes`` -- write a pair of builds' changes as the wiki's two-column changelog, under the same tree; with ``--backfill``, every pair of the archive and the History."""

from __future__ import annotations

import argparse
import time
from collections.abc import Collection, Mapping
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

from idleonwikibot.core.cli.changelog_history import build_order, days_of, write_history
from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.diff import fingerprints, stored_change
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion, holding_data
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.published import years
from idleonwikibot.core.store.rederive import (
    CannotRederive,
    needs_rederiving,
    rederive,
    rederive_pair,
)
from idleonwikibot.core.store.report import AT_THE_TIME, DATA_LIMIT, REDERIVED, Changelog
from idleonwikibot.core.store.report import _data as report_data
from idleonwikibot.core.wiki import changelog_store, changes, handover
from idleonwikibot.core.wiki.changelog_page.page import write
from idleonwikibot.core.wiki.changelog_page.rows import units_of
from idleonwikibot.core.wiki.changelog_page.titles import (
    MODULE,
    PART_ROWS,
    SPLIT_AT,
    area_text,
    area_title,
    data_title,
    page_text,
    page_title,
    rendered_size,
    split,
    unit_text,
    unit_title,
)
from idleonwikibot.core.wiki.changelog_store import Pending
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.trees import Tree, folder_of
from idleonwikibot.repos._core.version import Version
from idleonwikibot.views.picture_index import MissingIndex, PictureIndex


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    patch = subcommands.add_parser(
        "wiki-changes",
        help="Write a pair of builds' changes as the wiki's two-column page.",
    )
    patch.add_argument("old", nargs="?", help="The earlier build. Default: the pair.")
    patch.add_argument("new", nargs="?", help="The later build.")
    patch.add_argument(
        "--at-the-time",
        action="store_true",
        help=(
            "Compare the artefacts as each capture recorded them, rather than "
            "re-deriving both with today's code. Faster, and the pages then "
            "report fields our own models gained as though the game changed them."
        ),
    )
    patch.add_argument(
        "--rebuild",
        action="store_true",
        help=(
            "Re-derive both builds even if a cached re-derivation is there. "
            "The cache is keyed on the format and renderer versions and on the "
            "code that derived it, so this is needed only where the archive's "
            "inputs themselves are in doubt."
        ),
    )
    patch.add_argument(
        "--notes",
        action="store_true",
        help=(
            "Read the entries editors added (Data:Changelog <year> Notes) and write "
            "the newest build's History with them, comparing and drawing nothing else."
        ),
    )
    _add_backfill(patch)
    add_api(patch)
    add_exported_root(patch)
    add_common(patch)
    add_archive_root(patch)
    patch.set_defaults(handler=run_wiki_changes)


def _add_backfill(patch: argparse.ArgumentParser) -> None:
    """``wiki-changes``' options for a range of builds: compare and store, or redraw."""
    patch.add_argument(
        "--backfill",
        action="store_true",
        help=(
            "Every consecutive pair of the archive in build order (from <old> to "
            "<new> where given): compare each pair no stored change answers, store "
            "it, then draw every build's page and the History from the stored changes."
        ),
    )
    patch.add_argument(
        "--redraw",
        action="store_true",
        help=(
            "Draw every pair's page and the History from the stored changes alone, "
            "comparing nothing: for a restructure (places, joins, labels, hidden "
            "fields, holds). Refuses a pair with no stored change."
        ),
    )
    patch.add_argument(
        "--jobs",
        type=int,
        default=1,
        help=(
            "With --backfill: how many builds are re-derived and pairs compared "
            "at once. Each takes about 1.5 GB of memory."
        ),
    )
    patch.add_argument(
        "--recompare",
        nargs="*",
        metavar="REPOSITORY",
        help=(
            "With --backfill: compare again each stored pair holding a repository "
            "whose code moved since, and only what moved. With names or patterns "
            "('Gem*'), those alone, in a pair that recorded no code too."
        ),
    )
    patch.add_argument(
        "--stored",
        action="store_true",
        help="Draw from the pair's stored change where this code made it, as the update's changelog step just has.",
    )
    patch.add_argument(
        "--offline",
        action="store_true",
        help=(
            "Draw without measuring any page's render, so a page past the "
            "include cap is not split, and take editors' entries as last read."
        ),
    )


def _names_for(label: str, sections_root: Path) -> Names:
    """The repositories a changelog resolves its ids against, if this build has them.

    A drop's ``CardsZ27`` is `Glowfish Card` to a reader, and only a built
    `ItemRepo` knows that. The build has to have been extracted for one to
    exist, and an archived capture need not have been -- so a build with no
    sections falls back to writing the ids, which is a plainer page rather than
    no page at all.
    """
    try:
        return Source.for_version(Version(label, sections_root))
    except FileNotFoundError:
        print(
            f"  {label} has no extracted sections, so a drop names the item's id "
            f"rather than the item; extract it to resolve them"
        )
        return UNRESOLVED


def _compare(
    archive: Archive, old: ArchivedVersion, new: ArchivedVersion, args: argparse.Namespace, moved: Collection[str] = ()
) -> stored_change.Stored:
    """Compare a pair once and store it: the only step that reads both captures.

    Args:
        moved: The repositories of the pair's stored change to compare again; none compares every one.

    Raises:
        CannotRederive: If either side cannot be re-derived from the archive.
        ValueError: If the comparison holds no data comparison.
    """
    mode = AT_THE_TIME
    why = needs_rederiving((old, new))
    if not args.at_the_time:
        # A changelog page is published, so an unlike-for-unlike comparison is
        # worse here than in the terminal: a reader has no way to tell this
        # project's own models moving from the game moving, and the page does
        # not say. On 1.19b -> 1.20 that is 9,243 of 29,895 field lines and 29
        # whole pages. Re-derived always, not only where a capture's format is
        # behind: a capture at today's format was still written by the models
        # of its day (1.22 -> 1.23 at the time: 197 tables, re-derived: 45). The
        # cache, keyed by the code, makes a second asking cost nothing.
        if why is not None:
            print(f"  {why}")
        old, new = rederive_pair(
            archive,
            (old, new),
            progress=lambda step: print(f"  {step} ..."),
            rebuild=args.rebuild,
        )
        mode = REDERIVED
    names, root = _names_of(new, args.sections_root), stored_change.root_of(args.exported_root)
    previous = stored_change.load(root, old.label, new.label) if moved else None
    if previous is not None and previous.mode == mode:
        return changelog_store.compared_again(old, new, previous, moved, names, root, others=not args.recompare)[0]
    # The data comparison only: the stored change is drawn from it alone, and
    # the other four (sections, logic, assets, maps) cost most of a pair's time.
    report = Changelog(old=old, new=new, comparisons=[report_data(old, new, DATA_LIMIT)], mode=mode)
    return changelog_store.kept(report, names, root)


def _stored(old: ArchivedVersion, new: ArchivedVersion, exported_root: Path) -> stored_change.Stored | None:
    """The pair's stored change, where this code compared both builds re-derived; None where it must be compared."""
    held = stored_change.load(stored_change.root_of(exported_root), old.label, new.label)
    if held is None or changelog_store.stale(held) is not None or changelog_store.compared_by_other_code(held):
        return None
    return held if held.mode == REDERIVED else None


def _names_of(version: ArchivedVersion, sections_root: Path) -> Names:
    """The newer build's names: from its re-derivation's own sections where it was
    re-derived (an early-access build has none extracted), else as :func:`_names_for`."""
    rederived = version.directory / "sections" / version.directory.name
    if rederived.is_dir():
        try:
            return Source.for_version(Version(version.directory.name, version.directory / "sections"))
        except Exception as error:  # noqa: BLE001 - names are a nicety; the page is drawn with ids
            print(f"  {version.label}: names unresolved ({type(error).__name__}: {error}); drops name item ids")
            return UNRESOLVED
    return _names_for(version.label, sections_root)


def _index(label: str, exported_root: Path) -> PictureIndex | None:
    try:
        return PictureIndex.load(label, exported_root)
    except MissingIndex:
        return None


def _pictures_for(label: str, order: list[str], exported_root: Path) -> PictureIndex | None:
    """The build's picture index, else the newest one written; ``None`` where none is."""
    for one in [label, *reversed(order)]:
        index = _index(one, exported_root)
        if index is not None:
            if one != label:
                print(f"  {label} has no picture index; its rows' pictures are read from {one}'s")
            return index
    return None


def _draw(
    stored: stored_change.Stored, days: Mapping[str, str | None], exported_root: Path, wiki: Wiki | None = None
) -> Path:
    """Draw one build's page from its stored change into the build's changelog tree.

    ``days`` is every build's publication day, in build order.

    With ``wiki``, the page's render is measured (nothing saved) and a page past
    :data:`SPLIT_AT` is split by area.
    """
    root = folder_of(exported_root / stored.new, Tree.CHANGES)
    # **Cleared before writing, not swept afterwards.** The tree is named for
    # the newer build alone, so every comparison ending at this version writes
    # here whatever it compared; a page this run does not produce would
    # otherwise survive from the last one, in a directory the upload reads by
    # listing.
    cleared = changes.empty(root)
    changes.write_pair(root, stored.old, stored.new, stored.mode)
    built = changelog_store.draw(stored, _pictures_for(stored.new, list(days), exported_root))
    path = write(root, built, years(days).get(stored.new, ""))
    print(f"{stored.old} -> {stored.new}: {built.tables} tables -> {path}")
    if wiki is not None:
        data = path.read_text(encoding="utf-8")
        size = rendered_size(wiki, stored.new, data)
        # A page too large for Lua's memory renders an error of a few bytes: it
        # splits as one too large for the include cap does (1.00's 1.6 MB data).
        failed = "scribunto-error" in wiki.rendered_with(
            page_title(stored.new), page_text(stored.new),
            data_title(stored.new), data, "json",
        )
        print(f"  renders {size:,} bytes post-expand" + (", with a Lua error" if failed else ""))
        if size > SPLIT_AT or failed:
            _split(stored.new, built.page, path.read_text(encoding="utf-8"), root, wiki)
    print(f"  compared using {stored.mode}")
    if cleared:
        print(f"  cleared {len(cleared)} file(s) an earlier comparison left")
    for name, why in built.held.items():
        print(f"  HELD {name}: {why}")
    for label in built.unchecked:
        print(f"  NOT CHECKED {label} recorded no problems, so no repository could be held for it")
    for one in built.undecided:
        print(f"  UNDECIDED {one}: a chance or a rate number_templates.toml does not answer; published as written")
    return root


def _split(build: str, page: dict[str, Any], data: str, root: Path, wiki: Wiki) -> None:
    """Split a build page past the cap: by area; an area still past it by system; a
    system still past it in parts of :data:`PART_ROWS` rows. Each page
    is measured, nothing saved, and one still past the cap is named."""
    cap = SPLIT_AT
    areas = [area["name"] for area in page["areas"]]
    # Measured as the module this checkout sends will draw them.
    local = handover.FOLDER / handover.filename_for(f"Module:{MODULE}")
    draft = local.read_text(encoding="utf-8") if local.is_file() else ""
    units: dict[str, dict[str, int]] = {}
    for area in page["areas"]:
        name = area["name"]
        title = area_title(build, name)
        if rendered_size(wiki, build, data, title, area_text(build, name), draft) <= cap:
            continue
        units[name] = {}
        for unit, longest in units_of(area):
            title = unit_title(build, name, unit)
            whole = rendered_size(wiki, build, data, title, unit_text(build, name, unit), draft)
            parts = 1 if whole <= cap else -(-longest // PART_ROWS)
            units[name][unit] = parts
            for k in range(1, parts + 1) if parts > 1 else ():
                one = rendered_size(
                    wiki, build, data, unit_title(build, name, unit, k),
                    unit_text(build, name, unit, part=k), draft,
                )
                if one > cap:
                    print(f"  STILL OVER {unit_title(build, name, unit, k)}: renders {one:,} bytes")
        print(f"  SPLIT {name} by system: {', '.join(f'{u} ({p} parts)' if p > 1 else u for u, p in units[name].items())}")
    split(root, areas, units)
    print(f"  SPLIT by area: past {cap:,} bytes, drawn as {len(areas)} area pages")


def _history(archive: Archive, new: ArchivedVersion, root: Path, args: argparse.Namespace) -> int:
    """The list of every build page written, and the History from every stored pair, up to ``new``."""
    names = _names_for(new.label, args.sections_root)
    if not isinstance(names, Source):
        return fail(f"the History names its articles from {new.label}'s repositories: extract it")
    return write_history(build_order(archive), new, names, root, args.exported_root, None if args.offline else Wiki(api_for(args.api)))


@holding_data()
def run_wiki_changes(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    if args.backfill or args.redraw:
        return _run_backfill(archive, args)
    exported_root: Path = args.exported_root
    try:
        old, new = archive.resolve_pair(args.old, args.new)
        if args.notes:
            return _history(archive, new, folder_of(exported_root / new.label, Tree.CHANGES), args)
        stored = (_stored(old, new, exported_root) if args.stored else None) or _compare(archive, old, new, args)
    except (KeyError, ValueError, CannotRederive) as error:
        return fail(error)
    stored = changelog_store.with_older_checked(stored_change.root_of(exported_root), stored, old, new, archive)
    root = _draw(stored, days_of(build_order(archive)), exported_root, None if args.offline else Wiki(api_for(args.api)))
    if (code := _history(archive, new, root, args)) != 0:
        return code
    print(f"  {data_title(new.label)} and {page_title(new.label)}")
    return 0


def _derive_one(job: tuple[Archive, VersionEntry]) -> tuple[str, str]:
    """One capture re-derived into the cache, in a worker: its label and any error."""
    archive, entry = job
    try:
        rederive(archive, entry)
    except Exception as error:  # noqa: BLE001 - reported per build; its pair then fails on its own
        return entry.label, f"{type(error).__name__}: {error}"
    return entry.label, ""


def _compare_one(job: tuple[Archive, Pending, argparse.Namespace]) -> str:
    """One pair compared and stored, in a worker: an error, or nothing."""
    archive, (old, new, _why, moved), args = job
    try:
        _compare(archive, old, new, args, moved)
    except Exception as error:  # noqa: BLE001 - returned as text: an exception that cannot cross back breaks the pool
        return f"{type(error).__name__}: {error}"
    return ""


def _run_backfill(archive: Archive, args: argparse.Namespace) -> int:
    """Every consecutive pair of the archive: compare what no stored change answers, then draw all.

    ``--redraw`` compares nothing: every pair must already be stored. A stored
    pair is drawn as stored, whatever code compared it; ``--recompare`` compares
    again the repositories whose code moved since.
    """
    builds = build_order(archive)
    order = [one.label for one in builds]
    first: str | None = args.old
    last: str | None = args.new
    start = order.index(first) if first in order else 0
    end = order.index(last) + 1 if last in order else len(order)
    pairs = list(zip(builds[start:end - 1], builds[start + 1:end], strict=True))
    store_root = stored_change.root_of(args.exported_root)
    if unknown := fingerprints.unknown(args.recompare or ()):
        return fail(f"no repository answers to {', '.join(unknown)}")
    todo = changelog_store.pending(pairs, store_root, args.recompare)
    if todo and args.redraw:
        old, new, why, _moved = todo[0]
        return fail(f"{old.label} -> {new.label}: {why}; run --backfill to compare it")
    if todo:
        print(f"{len(todo)} pair(s) to compare, {args.jobs} at a time")
        if args.jobs > 1 and not args.at_the_time:
            # Every capture the pairs need, derived side by side first, so the
            # comparisons below read each from the cache.
            wanted = {one.entry.sha256: one for pair in todo for one in pair[:2]}
            began = time.monotonic()
            with ProcessPoolExecutor(max_workers=args.jobs) as pool:
                for label, error in pool.map(_derive_one, [(one.archive or archive, one.entry) for one in wanted.values()]):
                    print(f"  {label}: {error or 'derived'}")
            print(f"  derived {len(wanted)} build(s) in {time.monotonic() - began:.0f} s")
        began = time.monotonic()
        with ProcessPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            for (old, new, *_), error in zip(todo, pool.map(_compare_one, [(archive, one, args) for one in todo]), strict=True):
                print(f"{old.label} -> {new.label}: " + (f"FAILED {error}" if error else "compared and stored"))
        print(f"  compared {len(todo)} pair(s) in {time.monotonic() - began:.0f} s")
    # Drawn from what is stored: a pair that failed is named and left out, and
    # the next run compares it again.
    stored: list[stored_change.Stored] = []
    missing: list[str] = []
    for old, new in pairs:
        found = stored_change.load(store_root, old.label, new.label)
        if found is None:
            missing.append(f"{old.label} -> {new.label}")
            continue
        stored.append(changelog_store.with_older_checked(store_root, found, old, new, archive))
    for gap in missing:
        print(f"  NOT STORED {gap}: drawn without it; run --backfill again to compare it")
    root = None
    wiki = None if args.offline else Wiki(api_for(args.api))
    for one in stored:
        root = _draw(one, days_of(builds), args.exported_root, wiki)
    if root is None:
        return fail("no pair to draw")
    return _history(archive, builds[order.index(stored[-1].new)], root, args)
