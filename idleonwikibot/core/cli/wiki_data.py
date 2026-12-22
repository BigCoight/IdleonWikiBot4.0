"""``wiki-data`` -- build the pages this project owns and write them to disk.

Every other wiki command renders a page the wiki already has. This one builds
the pages **the bot owns outright**: created by it, replaced by it, and
carrying a notice saying so. **It sends nothing**: `wiki-update` compares them
with the wiki and sends the ones that differ.

``--only`` narrows a run to the pages whose title holds the text, and **builds only
those**. ``--changed-only`` builds only the pages that read something that changed
between the build and the one before it (``reads_map``); the others are named as left
alone. **A page that cannot be built is refused and named; the others still build.**

**Only the data pages are ever sent**, by `wiki-update`. The module, the store
template, the display templates and the notes page are written once by a person
and then belong to whoever maintains the wiki; `data_pages.only_data` refuses
anything that is not a ``Module:*/data.json``.

The pages are written to ``exported/<version>/wiki/`` with a manifest giving
each one its title.

**A page title is not a filename**, which is why the manifest exists:
``Module:IdleonWikiBot/Companions.json`` cannot be a file on Windows.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.cli.common import add_archive_root, add_common, fail
from idleonwikibot.core.cli.resolve import NotExtracted, sections_for
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import data_pages, glyphs, reads_map
from idleonwikibot.core.wiki.data_page import DataPage
from idleonwikibot.core.wiki.page_build import kept_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version

#: Where the owned pages are written, beside the rendered ones.
FOLDER = "wiki"

#: The manifest naming each file's page, since a title cannot be a filename.
MANIFEST = "_pages.json"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    write = subcommands.add_parser(
        "wiki-data",
        help="Build the data pages this project owns and write them under "
        "exported/. Sends nothing; wiki-update puts them on the wiki.",
    )
    add_build_arguments(write)
    add_common(write)
    add_archive_root(write)
    write.set_defaults(handler=run_wiki_data)


def add_build_arguments(parser: argparse.ArgumentParser) -> None:
    """The arguments that choose which build and which pages."""
    parser.add_argument("--version", help="Which build. Omit to use the newest capture.")
    parser.add_argument(
        "--only",
        help="Just the pages whose title mentions this, case-insensitively. Only those are built.",
    )
    parser.add_argument(
        "--changed-only",
        action="store_true",
        help="Build only the pages that read a repository, section or fact that changed since the "
        "previous build (or whose code changed), by the reads recorded on the last full run.",
    )


@dataclass
class Run:
    """One build of the pages: the label, what was built, and what was left out and why."""

    label: str
    built: data_pages.Built
    #: A page's title to why it was left alone (``--changed-only``).
    left_alone: dict[str, str] = field(default_factory=dict)
    #: Why every page was built although ``--changed-only`` was asked.
    note: str = ""
    #: What moved between the builds, when the update report was read.
    changed: reads_map.Changed | None = None
    source: Source | None = None

    @property
    def pages(self) -> list[DataPage]:
        return self.built.pages


def exported_of(args: argparse.Namespace) -> Path:
    sections: Path = args.sections_root
    return sections.parent / "exported"


def _section_moved(sections: Path, label: str, previous: str, name: str) -> bool:
    now, then = sections / label / f"{name}.json", sections / previous / f"{name}.json"
    if generated_files.exists(now) != generated_files.exists(then):
        return True
    return generated_files.exists(now) and generated_files.read_bytes(now) != generated_files.read_bytes(then)


def changed_between(args: argparse.Namespace, label: str, direct_sections: set[str]) -> reads_map.Changed:
    """What the update report says moved, with the sections pages read directly compared on disk.

    Raises:
        FileNotFoundError: The build has no update report.
    """
    from idleonwikibot.core.store.update_report import load_report

    report = load_report(label, exported_of(args))
    moved = frozenset(
        name for name in direct_sections
        if report.previous and _section_moved(args.sections_root, label, report.previous, name)
    )
    return reads_map.Changed(
        frozenset(report.changed_repositories) | frozenset(report.new_problems) | frozenset(report.failed_repositories),
        frozenset(report.changed_facts) | frozenset(report.refused_facts),
        moved,
    )


def recorded_reads(args: argparse.Namespace, label: str) -> reads_map.ReadsMap | None:
    """The reads recorded beside this build's pages, else beside the newest build that has them."""
    root = exported_of(args)
    folders = [generated_files.place(root / label / FOLDER)] + [one / FOLDER for one in reversed(paths.listing(root)) if one.name != label]
    for folder in folders:
        found = reads_map.load(folder)
        if found is not None:
            return found
    return None


def build_run(args: argparse.Namespace) -> Run:
    """Build the pages, narrowed by ``--only`` and ``--changed-only``.

    Raises:
        MissingArtefact, NotExtracted, FileNotFoundError, KeyError: The build
            cannot be read.
        LookupError: ``--only`` matches no page.
    """
    _directory, resolved = sections_for(
        Archive(args.archive_root), args.version, args.sections_root
    )
    label = resolved.label
    source = Source.for_version(Version(label, args.sections_root))
    titles: set[str] | None = None
    left: dict[str, str] = {}
    note = ""
    changed: reads_map.Changed | None = None
    recorded = recorded_reads(args, label)
    if recorded is not None:
        try:
            changed = changed_between(args, label, {name for r in recorded.pages.values() for name in r.sections})
        except FileNotFoundError:
            changed = None
    if getattr(args, "changed_only", False):
        if recorded is None:
            note = "no reads are recorded yet (a full run records them), so every page is built"
        elif (stale := reads_map.stale_everywhere(recorded)) is not None:
            note = f"{stale}, so every page is built"
        elif changed is None:
            note = "no update report for this build, so every page is built"
        else:
            every = data_pages.titles_of(args.only)
            why = reads_map.must_build(recorded, every, changed)
            titles = set(why)
            left = {t: "nothing it reads changed" for t in every if t not in why}
    built = data_pages.build_each(source, label, args.only, titles, kept_pages(source.version), workers=None)
    if args.only and not built.pages and not built.refused:
        raise LookupError(f"no data page's title mentions {args.only!r}")
    if recorded is not None and (titles is not None or args.only):
        built.reads = recorded.merged(built.reads)
    return Run(label, built, left, note, changed, source)


def build_pages(args: argparse.Namespace) -> tuple[str, list[DataPage]]:
    """The build's label and every page it produces, narrowed by ``--only``; a refusal is raised.

    Raises:
        MissingArtefact, NotExtracted, FileNotFoundError, KeyError: The build
            cannot be read.
        LookupError: ``--only`` matches no page, or a page could not be built.
    """
    run = build_run(args)
    if run.built.refused:
        first = next(iter(run.built.refused.items()))
        raise LookupError(f"{first[0]} could not be built: {first[1]}")
    return run.label, run.pages


def write_local(
    args: argparse.Namespace, label: str, owned: list[DataPage], reads: reads_map.ReadsMap | None = None
) -> Path:
    """Write the pages, their manifest and the reads recorded for them under ``exported/<label>/wiki/``."""
    sections: Path = args.sections_root
    root = sections.parent / "exported" / label / FOLDER
    root.mkdir(parents=True, exist_ok=True)
    for page in owned:
        (root / page.filename).write_text(page.text, encoding="utf-8", newline="\n")
    (root / MANIFEST).write_text(
        json.dumps([one.as_manifest() for one in owned], indent=2) + "\n",
        encoding="utf-8",
    )
    if reads is not None:
        reads_map.save(reads, root)
    return root


def run_wiki_data(args: argparse.Namespace) -> int:
    try:
        run = build_run(args)
    except (MissingArtefact, NotExtracted, FileNotFoundError, KeyError, LookupError) as error:
        return fail(error)
    root = write_local(args, run.label, run.pages, run.built.reads)
    for page in run.pages:
        print(f"  {len(page.text):8,} bytes  {page.title}")
    print(f"{len(run.pages)} pages -> {root}")
    report_run(run)
    for line in glyphs.unmapped((page.title, page.text) for page in run.pages):
        print(f"  glyph not drawn  {line}")
    print()
    print("nothing was sent. `wiki-update` puts these on the wiki.")
    return 1 if run.built.refused else 0


def report_run(run: Run, with_facts: bool = True) -> None:
    """Say what a run refused, found short of a fact and left alone."""
    if run.note:
        print(f"  note: {run.note}")
    if run.left_alone:
        print(f"{len(run.left_alone)} pages left alone: nothing they read changed")
    for title, error in run.built.refused.items():
        print(f"  REFUSED {title}: {error}")
    for title, lines in run.built.misnamed.items():
        for line in lines:
            print(f"  MISNAMED ITEM {title}: {line}")
    for title, facts in run.built.broken.items() if with_facts else []:
        print(f"  FACT MISSING {title}: {', '.join(facts)}")
