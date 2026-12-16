"""``wiki-pictures`` -- the picture index of one build: every row's wiki file, item or reason.

Reads each repository's rows, the build's images export and the wiki's file list with
SHA-1 (read-only), and writes ``exported/<v>/pictures.json``, which the changelog and the
bonus lists read (:mod:`idleonwikibot.core.wiki.picture_index`). Sends nothing. Run it
after ``images --version <v>`` and again after pictures are uploaded.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import UTC, datetime
from typing import Any

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import picture_index, shared_names
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.wiki_file_list import WikiFiles
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-pictures",
        help="Index every row's picture for one build: the wiki file holding its sprite, "
        "the file its naming gives, its item, or why it has none. Reads the wiki; sends nothing.",
    )
    add_version(command)
    add_common(command)
    add_api(command)
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def rows_of(source: Source, problems: list[str]) -> dict[str, dict[str, dict[str, Any]]]:
    """Every repository's rows as the export writes them; one that cannot build is reported."""
    found: dict[str, dict[str, dict[str, Any]]] = {}
    for repo_cls in all_repositories():
        try:
            repo = source.repo(repo_cls)
            found[repo_cls.__name__] = {str(key): row.model_dump(by_alias=True, mode="json")
                                        for key, row in repo.items()}
        except Exception as error:  # noqa: BLE001 -- a repository that cannot build has no rows to picture; reported
            problems.append(f"{repo_cls.__name__}: not built ({type(error).__name__}: {error})")
    return found


def run(args: argparse.Namespace) -> int:
    try:
        _directory, resolved = sections_for(Archive(args.archive_root), args.version, args.sections_root)
        game = picture_index.game_hashes(generated_files.place(args.exported_root / resolved.label / "images"))
        listed_at = datetime.now(UTC).isoformat(timespec="seconds")
        wiki = WikiFiles.from_wiki(Wiki(api_for(args.api)))
    except (MissingArtefact, NotExtracted, FileNotFoundError, WikiError) as error:
        return fail(error)
    unbuilt: list[str] = []
    source = Source.for_version(Version(resolved.label, args.sections_root))
    rows = rows_of(source, unbuilt)
    unbuilt += shared_names.problems(source)
    built = picture_index.build(rows, game, wiki, titles=source.titles())
    built.problems[:0] = unbuilt
    path = picture_index.write(built, resolved.label, args.exported_root, listed_at)
    kinds: Counter[str] = Counter()
    for entries in built.rows.values():
        for entry in entries.values():
            kinds[next((one for one in ("file", "item", "none", "want") if one in entry), "nothing")] += 1
    by: Counter[str] = Counter(entry["by"] for entries in built.rows.values()
                               for entry in entries.values() if "by" in entry)
    print(f"{resolved.label}: {sum(kinds.values())} rows in {len(built.rows)} repositories; "
          f"{len(game)} game pictures; {len(wiki.names)} wiki files")
    print("  " + ", ".join(f"{kind} {count}" for kind, count in kinds.most_common()))
    print("  files by " + ", ".join(f"{kind} {count}" for kind, count in by.most_common()))
    for problem in built.problems:
        print(f"  PROBLEM {problem}")
    print(f"  -> {path}")
    return 0
