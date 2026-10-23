"""``wiki`` -- write the wiki's pages, and check them against a reference export.

Four commands. ``wiki`` writes one version's pages under
``exported/<version>/wikitext/``; ``wiki-changes`` writes the two-column
changelog for a pair of builds under the same tree; ``wiki-diff`` reads that
output beside a 3.0 export of the same pages and says how many are the same and
why the rest are not; ``wiki-upload`` puts them on the wiki, and does not
unless it is told to.

**The upload is never the default, and it asks twice.** It prints what it would
do and stops; the run that actually writes says so on the command line; and then
it says out loud what it is about to publish and waits for a yes. The wiki is
public and an edit is not something anybody undoes in bulk, so the second
question is asked once the count is known rather than before it.

**The count is the point.** A page that is "close" to the reference is a page
nobody can check, so the comparison reports how many are identical byte for byte,
how many differ only for reasons that belong to the reference itself, and lists
what is left over for a person to judge.
"""

from __future__ import annotations

import argparse
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from difflib import unified_diff
from pathlib import Path
from typing import Any

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import (
    NotExtracted,
    Resolution,
    add_version,
    resolve,
    sections_for,
)
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.store.archive import Archive, ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.published import pacific_day, published
from idleonwikibot.core.store.rederive import (
    CannotRederive,
    needs_rederiving,
    rederive,
    rederive_pair,
)
from idleonwikibot.core.store.report import AT_THE_TIME, DATA_LIMIT, REDERIVED, Changelog
from idleonwikibot.core.store.report import _data as report_data
from idleonwikibot.core.wiki import (
    changelog_history,
    changelog_page,
    changelog_store,
    changes,
    handover,
    settle,
    upload,
)
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.compare import Difference, Kind, Report, compare_tree
from idleonwikibot.core.wiki.export import WRITERS, export_wikitext
from idleonwikibot.core.wiki.picture_index import MissingIndex, PictureIndex
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.trees import Tree, folder_of, root_of, title_of
from idleonwikibot.paths import ARCHIVE_ROOT, OLD_ARCHIVE_ROOT
from idleonwikibot.repos.version import Version

#: Differences that belong to the reference rather than to what this project
#: renders: text it lost, values it truncated, and prose it holds because
#: somebody typed it onto the wiki. A page differing only in these is a page the
#: two agree about.
REFERENCE_OWN = frozenset(
    {Kind.PUNCTUATION, Kind.TRUNCATION, Kind.PROSE, Kind.PLACEHOLDER}
)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    write = subcommands.add_parser(
        "wiki", help="Write this version's wiki pages as MediaWiki templates."
    )
    add_version(write)
    write.add_argument("--only", help="Write just this repository's pages.")
    write.add_argument(
        "--strict",
        action="store_true",
        help="Raise on a bad value instead of warning. For verification runs.",
    )
    add_exported_root(write)
    add_common(write)
    add_archive_root(write)
    write.set_defaults(handler=run_wiki)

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
        action="store_true",
        help=(
            "With --backfill: compare every pair in the range again, for a change "
            "to what is compared (a model, a fact, the comparison itself)."
        ),
    )
    patch.add_argument(
        "--offline",
        action="store_true",
        help=(
            "Write the History without measuring each system article's room "
            "under the include cap; its footer then draws every build."
        ),
    )
    add_api(patch)
    add_exported_root(patch)
    add_common(patch)
    add_archive_root(patch)
    patch.set_defaults(handler=run_wiki_changes)

    diff = subcommands.add_parser(
        "wiki-diff",
        help="Compare written pages against a 3.0 wikitext export.",
    )
    add_version(diff)
    diff.add_argument(
        "--reference",
        type=Path,
        required=True,
        help="A 3.0 `exported/wikitext/` directory.",
    )
    diff.add_argument("--only", help="Compare just this repository's pages.")
    diff.add_argument(
        "--show",
        type=int,
        default=0,
        help="Print this many unexplained differences per repository.",
    )
    diff.add_argument(
        "--settle",
        action="store_true",
        help=(
            "For every line the comparison leaves unclassified, ask the archive "
            "which side is right: a value that moved between two builds we hold "
            "is the game's, one that never moved is left for a person. Reads "
            "every capture, so it takes minutes."
        ),
    )
    add_exported_root(diff)
    add_common(diff)
    add_archive_root(diff)
    diff.set_defaults(handler=run_wiki_diff)

    send = subcommands.add_parser(
        "wiki-upload",
        help="Put the written pages on the wiki. Prints the plan and stops "
        "unless --upload is given.",
    )
    add_version(send)
    add_api(send)
    send.add_argument(
        "--tree",
        choices=[Tree.REPO.value, Tree.CHANGES.value],
        default=Tree.REPO.value,
        help="Which written pages to send: `repo` for the entity pages that "
        "`wiki` writes, `changes` for the changelog that `wiki-changes` writes.",
    )
    send.add_argument(
        "--only",
        help="Narrow the run to one name: a directory, a written file, or a "
        "page. Under `--tree changes` those are the category (`Item`), the "
        "repository (`SpecificItemRepo`) and the page (`Items`), and any of "
        "the three is accepted.",
    )
    send.add_argument(
        "--username",
        help=f"The wiki account. Defaults to ${upload.USER_VAR}, then to the "
        f"credentials file. There is no argument that carries a password.",
    )
    send.add_argument(
        "--credentials",
        type=Path,
        # The resolved default is deliberately not written in: the help text
        # is what `commands --write` puts in the committed docs, and this one
        # is a path under whoever's checkout ran it.
        help=f"A TOML file holding `username` and `password`. Defaults to "
        f"${upload.CREDENTIALS_VAR}, then to `{upload.CREDENTIALS}` in the "
        f"directory holding the checkout. Refused if it sits inside a git "
        f"working tree. A bot password from the wiki's Special:BotPasswords "
        f"belongs here, not a real one.",
    )
    send.add_argument(
        "--adopt",
        action="store_true",
        help="Overwrite pages that exist without the generated marker, taking "
        "them over. Off by default: a page this project did not write is "
        "left alone and reported.",
    )
    send.add_argument(
        "--yes",
        action="store_true",
        help="Answer the confirmation. For a run with nobody watching it.",
    )
    send.add_argument(
        "--upload",
        action="store_true",
        help="Actually write the pages. Without this nothing is sent.",
    )
    send.add_argument(
        "--diff",
        action="store_true",
        help="Print the full wikitext difference for every page that changes.",
    )
    send.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Stop after this many pages. 0 means all of them.",
    )
    add_exported_root(send)
    add_common(send)
    add_archive_root(send)
    send.set_defaults(handler=run_wiki_upload)



def run_wiki(args: argparse.Namespace) -> int:
    try:
        directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        resolved.report()
        print(f"reading {directory}")
        version = Version(resolved.label, args.sections_root, strict=args.strict)
        export = export_wikitext(
            version, args.exported_root / resolved.label, only=args.only
        )
    except (NotExtracted, MissingArtefact, FileNotFoundError, KeyError) as error:
        return fail(error)

    print(f"{export.pages} pages -> {export.pages_root}")
    if export.absent:
        print(f"not in {resolved.label}: {', '.join(sorted(export.absent))}")
    for repository, title in export.unfilable:
        print(f"cannot be a filename: {repository}/{title}")
    if version.warnings:
        print()
        print(version.warning_summary())
    return 0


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
    archive: Archive, old: ArchivedVersion, new: ArchivedVersion, args: argparse.Namespace
) -> changelog_store.Stored:
    """Compare a pair once and store it: the only step that reads both captures.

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
    # The data comparison only: the stored change is drawn from it alone, and
    # the other four (sections, logic, assets, maps) cost most of a pair's time.
    report = Changelog(old=old, new=new, comparisons=[report_data(old, new, DATA_LIMIT)], mode=mode)
    return changelog_store.kept(report, _names_of(new, args.sections_root), changelog_store.root_of(args.exported_root))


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


def _pictures_for(label: str, order: list[str], exported_root: Path) -> PictureIndex | None:
    """The build's picture index, else the newest one written; ``None`` where none is."""
    for one in [label, *reversed(order)]:
        try:
            index = PictureIndex.load(one, exported_root)
        except MissingIndex:
            continue
        if one != label:
            print(f"  {label} has no picture index; its rows' pictures are read from {one}'s")
        return index
    return None


def _draw(
    stored: changelog_store.Stored, order: list[str], exported_root: Path, wiki: Wiki | None = None
) -> Path:
    """Draw one build's page from its stored change into the build's changelog tree.

    With ``wiki``, the page's render is measured (nothing saved) and a page past
    :data:`changelog_page.SPLIT_AT` is split by area.
    """
    root = folder_of(exported_root / stored.new, Tree.CHANGES)
    # **Cleared before writing, not swept afterwards.** The tree is named for
    # the newer build alone, so every comparison ending at this version writes
    # here whatever it compared; a page this run does not produce would
    # otherwise survive from the last one, in a directory the upload reads by
    # listing.
    cleared = changes.empty(root)
    changes.write_pair(root, stored.old, stored.new, stored.mode)
    built = changelog_store.draw(stored, _pictures_for(stored.new, order, exported_root))
    path = changelog_page.write(root, built)
    print(f"{stored.old} -> {stored.new}: {built.tables} tables -> {path}")
    if wiki is not None:
        data = path.read_text(encoding="utf-8")
        size = changelog_page.rendered_size(wiki, stored.new, data)
        # A page too large for Lua's memory renders an error of a few bytes: it
        # splits as one too large for the include cap does (1.00's 1.6 MB data).
        failed = "scribunto-error" in wiki.rendered_with(
            changelog_page.page_title(stored.new), changelog_page.page_text(stored.new),
            changelog_page.data_title(stored.new), data, "json",
        )
        print(f"  renders {size:,} bytes post-expand" + (", with a Lua error" if failed else ""))
        if size > changelog_page.SPLIT_AT or failed:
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


def _build_order(archive: Archive) -> list[ArchivedVersion]:
    """Every archived build in build order: ``archive-old/``'s early-access builds,
    then the archive's own, so the pair across the renumbering (EA2.41 -> 1.00)
    is one pair like any other."""
    old = Archive(OLD_ARCHIVE_ROOT) if archive.root == ARCHIVE_ROOT and OLD_ARCHIVE_ROOT.is_dir() else None
    early = [old.open(entry) for entry in old.in_build_order()] if old is not None else []
    return [*early, *(archive.open(entry) for entry in archive.in_build_order())]


def _split(build: str, page: dict[str, Any], data: str, root: Path, wiki: Wiki) -> None:
    """Split a build page past the cap: by area; an area still past it by system; a
    system still past it in parts of :data:`changelog_page.PART_ROWS` rows. Each page
    is measured, nothing saved, and one still past the cap is named."""
    cap = changelog_page.SPLIT_AT
    areas = [area["name"] for area in page["areas"]]
    # Measured as the module this checkout sends will draw them.
    local = handover.FOLDER / handover.filename_for(f"Module:{changelog_page.MODULE}")
    draft = local.read_text(encoding="utf-8") if local.is_file() else ""
    units: dict[str, dict[str, int]] = {}
    for area in page["areas"]:
        name = area["name"]
        title = changelog_page.area_title(build, name)
        if changelog_page.rendered_size(wiki, build, data, title, changelog_page.area_text(build, name), draft) <= cap:
            continue
        units[name] = {}
        for unit, longest in changelog_page.units_of(area):
            title = changelog_page.unit_title(build, name, unit)
            whole = changelog_page.rendered_size(wiki, build, data, title, changelog_page.unit_text(build, name, unit), draft)
            parts = 1 if whole <= cap else -(-longest // changelog_page.PART_ROWS)
            units[name][unit] = parts
            for k in range(1, parts + 1) if parts > 1 else ():
                one = changelog_page.rendered_size(
                    wiki, build, data, changelog_page.unit_title(build, name, unit, k),
                    changelog_page.unit_text(build, name, unit, part=k), draft,
                )
                if one > cap:
                    print(f"  STILL OVER {changelog_page.unit_title(build, name, unit, k)}: renders {one:,} bytes")
        print(f"  SPLIT {name} by system: {', '.join(f'{u} ({p} parts)' if p > 1 else u for u, p in units[name].items())}")
    changelog_page.split(root, areas, units)
    print(f"  SPLIT by area: past {cap:,} bytes, drawn as {len(areas)} area pages")


def _history(archive: Archive, new: ArchivedVersion, root: Path, args: argparse.Namespace) -> int:
    """The list of every build page and the History slices and index, from every
    build page written up to ``new``."""
    everything = _build_order(archive)
    order = [one.label for one in everything]
    dates = {one.label: pacific_day(published(one.entry)) for one in everything}
    listed = changelog_page.write_builds(root, changelog_page.builds(args.exported_root, order, dates))
    print(f"  builds: {listed}")
    names = _names_for(new.label, args.sections_root)
    history, first = changelog_history.from_archive(archive, args.exported_root, new, names, order)
    if not args.offline:
        systems = [title for kind, title in history.pages if kind == changelog_history.SYSTEM]
        try:
            wiki = Wiki(api_for(args.api))
            history.articles = changelog_history.articles(wiki, systems)
            history.room = changelog_history.rooms(wiki, {history.article(one) for one in systems} - {""})
        except WikiError as error:
            return fail(f"measuring the system pages' room: {error} (--offline writes without it)")
        print(f"  History: room measured on {len(history.room)} of {len(systems)} system page(s)")
        for title, article in sorted(history.articles.items()):
            print(f"  History of {title} on " + (article or "no article (its title leads to none)"))
        for _kind, title in sorted(history.subpages()):
            print(f"  History SUBPAGE {changelog_history.subpage_title(title)}: the whole History does not fit "
                  f"{title}'s room of {history.room[title]:,} bytes")
    changelog_history.write(root / changelog_history.FOLDER, history, first)
    print(f"  History: {len(history.builds)} build page(s), {len(history.slices)} system(s), "
          f"{len(history.pages)} page(s) -> {root / changelog_history.FOLDER}")
    return 0


def run_wiki_changes(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    if args.backfill or args.redraw:
        return _run_backfill(archive, args)
    try:
        old, new = archive.resolve_pair(args.old, args.new)
        stored = _compare(archive, old, new, args)
    except (KeyError, ValueError, CannotRederive) as error:
        return fail(error)
    order = [one.label for one in _build_order(archive)]
    root = _draw(stored, order, args.exported_root, None if args.offline else Wiki(api_for(args.api)))
    if (code := _history(archive, new, root, args)) != 0:
        return code
    print(f"  {changelog_page.data_title(new.label)} and {changelog_page.page_title(new.label)}")
    return 0


def _derive_one(job: tuple[Archive, VersionEntry]) -> tuple[str, str]:
    """One capture re-derived into the cache, in a worker: its label and any error."""
    archive, entry = job
    try:
        rederive(archive, entry)
    except Exception as error:  # noqa: BLE001 - reported per build; its pair then fails on its own
        return entry.label, f"{type(error).__name__}: {error}"
    return entry.label, ""


def _compare_one(job: tuple[Archive, ArchivedVersion, ArchivedVersion, argparse.Namespace]) -> str:
    """One pair compared and stored, in a worker: an error, or nothing."""
    archive, old, new, args = job
    try:
        _compare(archive, old, new, args)
    except Exception as error:  # noqa: BLE001 - returned as text: an exception that cannot cross back breaks the pool
        return f"{type(error).__name__}: {error}"
    return ""


def _run_backfill(archive: Archive, args: argparse.Namespace) -> int:
    """Every consecutive pair of the archive: compare what no stored change answers, then draw all.

    ``--redraw`` compares nothing: every pair must already be stored. A pair
    stored by other code is named and drawn as stored; ``--recompare`` compares
    every pair in the range again.
    """
    builds = _build_order(archive)
    order = [one.label for one in builds]
    start = order.index(args.old) if args.old in order else 0
    end = order.index(args.new) + 1 if args.new in order else len(order)
    pairs = list(zip(builds[start:end - 1], builds[start + 1:end], strict=True))
    store_root = changelog_store.root_of(args.exported_root)
    todo: list[tuple[ArchivedVersion, ArchivedVersion]] = []
    for old, new in pairs:
        found = changelog_store.load(store_root, old.label, new.label)
        why = changelog_store.stale(found)
        if why is None and found is not None and not args.recompare:
            continue
        if args.redraw:
            return fail(f"{old.label} -> {new.label}: {why or '--recompare'}; run --backfill to compare it")
        todo.append((old, new))
    if todo:
        print(f"{len(todo)} pair(s) to compare, {args.jobs} at a time")
        if args.jobs > 1 and not args.at_the_time:
            # Every capture the pairs need, derived side by side first, so the
            # comparisons below read each from the cache.
            wanted = {one.entry.sha256: one for pair in todo for one in pair}
            began = time.monotonic()
            with ProcessPoolExecutor(max_workers=args.jobs) as pool:
                for label, error in pool.map(_derive_one, [(one.archive or archive, one.entry) for one in wanted.values()]):
                    print(f"  {label}: {error or 'derived'}")
            print(f"  derived {len(wanted)} build(s) in {time.monotonic() - began:.0f} s")
        began = time.monotonic()
        with ProcessPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            for (old, new), error in zip(todo, pool.map(_compare_one, [(archive, old, new, args) for old, new in todo]), strict=True):
                print(f"{old.label} -> {new.label}: " + (f"FAILED {error}" if error else "compared and stored"))
        print(f"  compared {len(todo)} pair(s) in {time.monotonic() - began:.0f} s")
    # Drawn from what is stored: a pair that failed is named and left out, and
    # the next run compares it again.
    stored: list[changelog_store.Stored] = []
    missing: list[str] = []
    for old, new in pairs:
        found = changelog_store.load(store_root, old.label, new.label)
        if found is None:
            missing.append(f"{old.label} -> {new.label}")
            continue
        stored.append(found)
    for gap in missing:
        print(f"  NOT STORED {gap}: drawn without it; run --backfill again to compare it")
    root = None
    wiki = None if args.offline else Wiki(api_for(args.api))
    for one in stored:
        root = _draw(one, order, args.exported_root, wiki)
    if root is None:
        return fail("no pair to draw")
    return _history(archive, builds[order.index(stored[-1].new)], root, args)


def run_wiki_diff(args: argparse.Namespace) -> int:
    if not args.reference.is_dir():
        return fail(f"no reference wikitext at {args.reference}")
    try:
        _directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
    except (MissingArtefact, NotExtracted) as error:
        return fail(error)

    ours_root = folder_of(args.exported_root / resolved.label, Tree.REPO)
    if not ours_root.is_dir():
        return fail(f"nothing written at {ours_root}; run `wiki` first")

    names = [args.only] if args.only else sorted(WRITERS)
    total = Report()
    reports: dict[str, list[Difference]] = {}
    for name in names:
        theirs = args.reference / name
        if not theirs.is_dir():
            print(f"{name:16} no reference directory")
            continue
        report = compare_tree(theirs, ours_root / name)
        _print_repository(name, report, args.show)
        reports[name] = report.differences
        _absorb(total, report)

    if len(names) > 1:
        print()
        _print_repository("all", total, 0)
    if args.settle:
        _print_settled(reports, Archive(args.archive_root))
    return 0


def _print_settled(
    reports: dict[str, list[Difference]], archive: Archive
) -> None:
    """Ask the archive which side is right, for every unclassified line.

    Oldest build first, which is what makes the run of values a history.
    """
    builds = [one.stated for one in archive.in_build_order() if one.stated]
    print()
    print(f"settling against {len(builds)} build(s) in the archive")
    found = settle.settle(
        reports, builds, progress=lambda label: print(f"  {label} ...", flush=True)
    )
    print()
    total: Counter[str] = Counter()
    for name in sorted(found):
        one = found[name]
        if not one.verdicts:
            continue
        print(one.render())
        total.update(one.by_verdict())
    print()
    print(f"all{'':14}{sum(total.values()):6} unclassified line(s)")
    for verdict in (settle.MOVED, settle.UNMOVED, settle.UNREACHED):
        if total[verdict]:
            print(f"{'':17}{total[verdict]:6}  {verdict}")


def _absorb(total: Report, one: Report) -> None:
    total.identical += one.identical
    total.differing += one.differing
    total.missing += one.missing
    total.added += one.added
    total.differences += one.differences


def _print_repository(name: str, report: Report, show: int) -> None:
    agreed = report.explained(REFERENCE_OWN)
    print(
        f"{name:16} {report.shared:5} shared  "
        f"{len(report.identical):5} identical  "
        f"{len(agreed):5} agree once the reference's own damage is set aside  "
        f"{len(report.added):4} new  {len(report.missing):4} missing"
    )
    pages = report.pages_by_kind()
    for kind, count in report.by_kind().most_common():
        print(f"{'':18}{count:6} lines  {len(pages[kind]):4} pages  {kind}")
    if not show:
        return
    unexplained = [one for one in report.differences if one.kind is Kind.VALUE]
    for one in unexplained[:show]:
        print(f"{'':18}{one.page}")
        print(f"{'':20}reference: {one.reference[:150]}")
        print(f"{'':20}ours     : {one.ours[:150]}")


def _written_pages(
    root: Path, tree: Tree, version: str, only: str | None
) -> list[tuple[str, str]]:
    """Every page in one tree, by the title it goes to the wiki under.

    Args:
        root: ``wikitext/``, which holds the trees and the records beside them.
        tree: Which tree to walk. **The naming scheme is the tree's**, so a
            caller that did not say which one it wanted could only guess what
            to call what it found.
        version: The build the pages were written from.
        only: One directory, one file, or one page -- **whichever a person
            would type**. The three disagree: under :attr:`Tree.CHANGES` the
            directory is a category (`Item`), the file is the repository
            (`SpecificItemRepo`) and the page is neither (`Items`). Asking for
            one name and getting nothing back, because the tree files things
            under a name the wiki never shows, is a refusal about this
            project's own filing convention.
    """
    if tree is Tree.CHANGES:
        return [
            (title, text)
            for title, text in changelog_page.written(root / tree.value, version)
            + changelog_history.written(root / tree.value / changelog_history.FOLDER)
            if not only or only in title
        ]
    found: list[tuple[str, str]] = []
    for folder in sorted((root / tree.value).iterdir()):
        if not folder.is_dir():
            continue
        for path in sorted(folder.rglob("*.txt")):
            title = title_of(tree, path, version)
            if only and only not in (
                folder.name,
                path.stem,
                title.rpartition("/")[2],
            ):
                continue
            found.append((title, path.read_text(encoding="utf-8")))
    return found


def _upload_label(args: argparse.Namespace, tree: Tree) -> Resolution:
    """Which build the run is uploading, asked the way this tree allows.

    An entity page is written *from* a build's extracted sections, so
    :func:`sections_for` is the right question and its refusal is a real one.
    A changelog page is not: it is written from two archived captures, and a
    pair re-derived from the archive need never have been extracted at all.
    Asking for sections there would refuse to upload pages that exist.
    """
    archive = Archive(args.archive_root)
    if tree is Tree.CHANGES:
        _found, resolved = resolve(archive, args.version)
        return resolved
    _directory, resolved = sections_for(archive, args.version, args.sections_root)
    return resolved


def _confirmed(question: str) -> bool:
    """Say what is about to be published, and take anything but yes for no.

    ``--upload`` says the run is not a dry run. This asks whether the person who
    typed it still means it **now that the plan is on the screen and the count
    is known** -- which is the moment the two differ, because a run that was
    going to write three pages and turns out to be writing forty is a different
    decision.

    A run with nothing attached to its input -- cron, a pipe, a captured
    stdin -- cannot answer, and an unanswered question about a public edit is a
    no. ``--yes`` is how such a run says it meant to be unattended. An
    interrupt at the prompt is a no for the same reason: somebody watching the
    plan scroll past and reaching for Ctrl-C has answered.
    """
    print()
    print(question)
    try:
        answer = input("Confirm [y/N] ").strip().lower()
    except (EOFError, OSError, KeyboardInterrupt):
        print()
        print("no answer; pass --yes for a run with nobody watching it")
        return False
    return answer in ("y", "yes")


def _about_to_write(
    run: upload.Run, tree: Tree, tree_root: Path, label: str
) -> str:
    """The one sentence the confirmation is answered against.

    Counts what would actually be **written**, not what was considered: a run
    over forty pages that finds two of them changed is uploading two, and a
    question saying forty is a question about the wrong thing.
    """
    writing = [
        one
        for one in run.plans
        if one.action in (upload.Action.CREATE, upload.Action.EDIT)
    ]
    taken = sum(1 for one in writing if one.adopted)
    if tree is Tree.CHANGES:
        pair = changes.read_pair(tree_root)
        about = (
            f"the changes between {pair[0]} and {pair[1]}"
            if pair
            else f"{label}'s changes"
        )
        where = f"under Changelog/{label}"
    else:
        about = f"{label}'s pages"
        where = "to the wiki"
    counted = f"{len(writing)} page" + ("" if len(writing) == 1 else "s")
    said = f"This will upload {about} as {counted} {where}."
    if taken:
        # Its own sentence rather than a second number in the first: somebody
        # about to take over a page they did not write should read that, not
        # infer it.
        carries = "carries" if taken == 1 else "carry"
        said += (
            f"\n{taken} of them {carries} no generated marker and would be "
            f"taken over, because --adopt was given."
        )
    return said


def run_wiki_upload(args: argparse.Namespace) -> int:
    tree = Tree(args.tree)
    try:
        resolved = _upload_label(args, tree)
    except (MissingArtefact, NotExtracted) as error:
        return fail(error)

    root = root_of(args.exported_root / resolved.label)
    tree_root = root / tree.value
    if not tree_root.is_dir():
        wrote = "wiki" if tree is Tree.REPO else "wiki-changes"
        return fail(f"nothing written at {tree_root}; run `{wrote}` first")

    if tree is Tree.CHANGES and changes.read_mode(tree_root) == AT_THE_TIME:
        # **A patch note is about the game, and this tree is not.** Compared
        # at-the-time, the two builds' artefacts were written by code months
        # apart, so every model this project has changed in between reads as
        # something the game did: on 1.20d -> 1.21 that is eleven whole pages,
        # including all 232 bubbles and all 273 cards.
        #
        # Refused rather than warned. The mode is recorded in the tree itself
        # and the reader of a published page has no way to know, so this is the
        # last point at which anything can tell.
        return fail(
            f"{tree_root} was compared using {AT_THE_TIME}, so its pages report "
            f"this project's own model changes as the game's. Re-derive both "
            f"builds before publishing:\n"
            f"    python -m idleonwikibot wiki-changes <old> {resolved.label}"
        )

    # A changelog sends its data page, then the page drawing it: written once,
    # one module call. Module:Changelog itself is a presentation page, created
    # with `wiki-pages` before the first build's page is sent.
    pages = _written_pages(root, tree, resolved.label, args.only)
    hub = changes.hub_title(resolved.label) if tree is Tree.CHANGES else ""
    data = changelog_page.data_title(resolved.label) if tree is Tree.CHANGES else ""
    if args.limit:
        pages = pages[: args.limit]
    if not pages:
        narrowed = f" matching {args.only!r}" if args.only else ""
        return fail(f"no pages under {tree_root}{narrowed}")

    wiki = Wiki(api_for(args.api))
    run = upload.Run()
    omitted = upload.omitted_pages(root)
    # Every JSON page (the build's data page, the History's slices and index)
    # is data: a marker comment would make it invalid JSON.
    ownership = {
        title: upload.Ownership.CREATED
        if title == hub
        else upload.Ownership.DATA
        if title == data or title.endswith(".json")
        else upload.Ownership.OWNED
        for title, _text in pages
    }
    try:
        for title, text in pages:
            why = omitted.get(title, "")
            sent = upload.last_sent(root, title)
            # The wiki is asked about a page only when the answer could change
            # what happens to it. A page that is not for the wiki, and one whose
            # text has not moved since it was last sent, are both settled here.
            current = (
                None
                if why or (sent is not None and sent == upload.sent_text(text, resolved.label, ownership[title]))
                else wiki.read(title)
            )
            run.plans.append(
                upload.plan_page(
                    title,
                    text,
                    current,
                    resolved.label,
                    sent=sent,
                    omitted=why,
                    adopt=args.adopt,
                    ownership=ownership[title],
                )
            )
    except WikiError as error:
        return fail(error)

    _print_plan(run, args.diff)
    if not args.upload:
        print()
        print("dry run -- nothing was sent. Pass --upload to write these pages.")
        upload.write_manifest(tree_root, resolved.label, run)
        return 0

    if not args.yes and not _confirmed(
        _about_to_write(run, tree, tree_root, resolved.label)
    ):
        print("cancelled -- nothing was sent.")
        # One rather than `fail`'s two: nothing went wrong. A person was asked
        # and said no, and a script wrapping this can tell that apart from a
        # wiki that would not answer.
        return 1

    try:
        username, password = upload.credentials(args.username, args.credentials)
    except upload.CredentialsProblem as error:
        return fail(error)
    if not username:
        return fail(
            f"no wiki account: pass --username, set ${upload.USER_VAR}, or put "
            f"`username` in {args.credentials or upload.credentials_home()}"
        )
    if not password:
        return fail(
            f"no wiki password: set ${upload.PASSWORD_VAR}, or put `password` "
            f"in {args.credentials or upload.credentials_home()}"
        )

    try:
        wiki.log_in(username, password)
        for plan in run.plans:
            if plan.action not in (upload.Action.CREATE, upload.Action.EDIT):
                continue
            wiki.edit(plan.title, plan.text, f"Generated from {resolved.label}")
            upload.record_sent(root, plan.title, plan.text)
            print(f"  {plan.action} {plan.title}")
    except WikiError as error:
        # A failure stops the run rather than carrying on: the next page is not
        # more likely to work, and half an upload is the state nobody can reason
        # about afterwards.
        upload.write_manifest(tree_root, resolved.label, run)
        return fail(error)

    run.uploaded = True
    print(f"written to {upload.write_manifest(tree_root, resolved.label, run)}")
    return 0


def _print_plan(run: upload.Run, show_diff: bool) -> None:
    counted = run.counted()
    for plan in run.plans:
        if plan.action in (upload.Action.SKIP, upload.Action.OMIT):
            continue
        sign = "+" if plan.delta >= 0 else ""
        size = "" if plan.action is upload.Action.REFUSE else f"  {sign}{plan.delta}"
        print(f"{plan.action:8} {plan.title}{size}")
        if plan.action is upload.Action.REFUSE:
            print("         page exists and is not marked as generated -- left alone")
        if plan.adopted:
            print("         page exists without the marker -- taken over by --adopt")
        if show_diff and plan.action is upload.Action.EDIT:
            for line in unified_diff(
                plan.current.splitlines(),
                plan.text.splitlines(),
                "on the wiki",
                "ours",
                lineterm="",
            ):
                print(f"    {line}")
    print()
    print(
        "  ".join(
            f"{count} {action}" for action, count in sorted(counted.items())
        )
        or "nothing to do"
    )
