"""``wiki-prose`` -- read the wiki's own prose and keep the current version.

The paragraph under a page's infobox was written by a person on the wiki, and
what this project holds of it was scraped once into a cache years ago. **That
copy is older by construction**, so uploading it would replace what people have
written since with what they had written before. This reads the live pages and
writes down what they say now.

**It only reads.** The client can log in and edit; this command touches neither,
and there is no flag that makes it. Putting pages *on* the wiki is
``wiki-upload``'s job and the maintainer's decision.

**Every difference is printed rather than quietly taken.** Where the wiki and
this project's copy differ the wiki's version is the one kept -- that is the
whole point -- but a paragraph that changed is somebody's edit and is worth
seeing, and two kinds are worth stopping on: prose the wiki has and this project
does not, and prose this project has that the wiki does not.

**A page that does not exist on the wiki is counted apart.** It is not a
difference, it is a page to create, and no entry is written for it: an empty one
would claim somebody had looked.
"""

from __future__ import annotations

import argparse
from collections import defaultdict

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import prose, prose_file
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.prose_drift import (
    Change,
    Difference,
    Report,
    differences_for,
)
from idleonwikibot.core.wiki.scrape import (
    INFOBOX,
    Cache,
    Outcome,
    Read,
    Target,
    read_pages,
    targets_for,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.paths import CACHE_ROOT
from idleonwikibot.repos._core.overrides import path_of
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.npcs.npc_repo import NpcRepo

#: Where fetched pages are kept between runs, so a second read costs nothing and
#: a run that fails at page two thousand starts again where it stopped.
PAGES_CACHE = CACHE_ROOT / "wiki-prose"

#: How many differences of each kind to show without being asked.
SHOWN = 1


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    read = subcommands.add_parser(
        "wiki-prose",
        help="Read the wiki's own prose for the pages this project writes, "
        "and keep the current version. Never edits the wiki.",
    )
    add_api(read)
    read.add_argument(
        "--version",
        help="Which build's pages to read, by the name the archive gives it. "
        "Omit to use the newest capture.",
    )
    read.add_argument(
        "--only",
        help=f"Read just one kind of page: {', '.join(sorted(INFOBOX))}.",
    )
    read.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Stop after this many pages. 0 means all of them.",
    )
    read.add_argument(
        "--cache",
        default=PAGES_CACHE,
        help="Where fetched pages are kept between runs.",
    )
    read.add_argument(
        "--report-only",
        action="store_true",
        help="Print what changed and write no file.",
    )
    read.add_argument(
        "--show",
        type=int,
        default=SHOWN,
        help="Print this many differences of each kind in full.",
    )
    add_common(read)
    add_archive_root(read)
    read.set_defaults(handler=run_wiki_prose)


def run_wiki_prose(args: argparse.Namespace) -> int:
    try:
        _directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        version = Version(resolved.label, args.sections_root)
        source = Source.for_version(version)
        targets = targets_for(source, only=args.only)
    except (MissingArtefact, NotExtracted, FileNotFoundError, KeyError) as error:
        return fail(error)

    if args.limit:
        targets = targets[: args.limit]
    print(f"{len(targets)} pages to read at {resolved.label}")

    try:
        reads = read_pages(Wiki(api_for(args.api)), targets, Cache(args.cache), say=print)
    except WikiError as error:
        return fail(error)

    report = _compare(reads, source)
    _print_outcomes(report)
    _print_changes(report, args.show)

    if args.report_only:
        print("\nreport only -- no file was written.")
        return 0
    written = prose_file.write(path_of("wiki_prose"), _entries(reads))
    print(f"\n{sum(len(one) for one in _entries(reads).values())} entries -> {written}")
    return 0


def _compare(reads: list[Read], source: Source) -> Report:
    """Every page's prose beside this project's, page by page."""
    report = Report(reads=list(reads))
    quests = _quests_of(source)
    for one in reads:
        report.differences.extend(
            differences_for(one, _ours_notes(one.target), _ours_quests(one, quests))
        )
    return report


def _quests_of(source: Source) -> dict[str, list[str]]:
    """Which quests the game gives each NPC, by the NPC's name."""
    return {
        str(npc.name): [str(quest.name) for quest in npc.quests]
        for _key, npc in source.repo(NpcRepo).items()
    }


def _ours_notes(target: Target) -> str:
    """The paragraph this project holds, as the comparison reads it.

    A page with no ``notes`` parameter and one carrying an empty parameter are
    the same to a reader comparing paragraphs -- neither says anything -- so
    both arrive here as nothing. The difference between them is the page's
    shape, and it is settled where the page is written.
    """
    if target.section == "npc":
        return prose.for_npc(target.key).notes or ""
    if target.section == "item":
        return prose.for_item(target.key) or ""
    return prose.for_enemy(target.key) or ""


def _ours_quests(read: Read, quests: dict[str, list[str]]) -> dict[str, str]:
    """What this project holds for each quest the game gives this NPC, as a page
    renders it.

    Keyed by the game's own quest names rather than by what this project's file
    holds: a name that file has and the game does not is a name nothing can be
    compared against, and one the game has and the file does not is exactly the
    case the unwritten space exists for.
    """
    if read.target.section != "npc":
        return {}
    held = prose.for_npc(read.target.key)
    return {name: held.quest_note(name) for name in quests.get(read.target.key, [])}


def _entries(reads: list[Read]) -> dict[str, list[prose_file.Entry]]:
    """What the prose file should say, from the pages that were read.

    A page that does not exist, redirects, or could not be read gets no entry.
    Only a page that was read says anything about what the wiki holds.
    """
    found: dict[str, list[prose_file.Entry]] = defaultdict(list)
    for one in reads:
        if one.outcome is not Outcome.READ or one.prose is None:
            continue
        found[one.target.section].append(
            prose_file.Entry(
                key=one.target.key,
                notes=one.prose.notes,
                quests={
                    name: note or ""
                    for name, note in one.prose.quests.items()
                    if prose_file.recorded(note)
                },
            )
        )
    return {name: found[name] for name in INFOBOX if name in found}


def _print_outcomes(report: Report) -> None:
    counted = report.outcomes()
    print()
    for outcome in Outcome:
        if counted.get(outcome):
            print(f"  {counted[outcome]:6} {outcome}")
    for one in report.reads:
        if one.outcome in (Outcome.UNREADABLE, Outcome.UNANSWERED):
            print(f"         {one.target.title}: {one.reason}")


def _print_changes(report: Report, show: int) -> None:
    counted = report.by_change()
    print(
        f"\n{sum(counted.values())} differences on {report.pages_differing()} pages; "
        "the wiki's version is the one kept"
    )
    for change, count in counted.most_common():
        print(f"  {count:6} {change}")
    if not show:
        return
    for change in (Change.REMOVED, Change.ADDED, Change.REWRITTEN):
        largest = report.largest(change)
        if largest is not None:
            _print_one(largest)


def _print_one(one: Difference) -> None:
    print(f"\n  {one.change}: {one.page} ({one.where})")
    print(f"    wiki: {one.wiki[:300]!r}")
    print(f"    ours: {one.ours[:300]!r}")
