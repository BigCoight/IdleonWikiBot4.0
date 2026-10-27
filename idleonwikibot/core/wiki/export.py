"""Write one version's wiki pages out, one file per page.

The layout mirrors the JSON export -- a directory per repository, a file per
entity -- so a page can be diffed against the one 3.0 wrote for the same thing
without anything having to be moved first::

    exported/<version>/wikitext/repo/<RepoName>/<Page title>.txt

One tree per kind of page, so nothing has to read a directory's name to find
out what is in it -- see :mod:`wiki.trees`. The records beside the pages, which
are not pages, stay at the top of ``wikitext/``.

**A page title is a filename here and a wiki page name there**, and the two are
the same string on purpose: a page written to a file nobody can map back to a
wiki page cannot be uploaded, and nothing in this project should be guessing the
mapping later.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.wiki import (
    drop_tables,
    enemy,
    item,
    npc,
    omit,
    recipes,
    shops,
    traps,
    weekly_boss,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.trees import Tree, root_of
from idleonwikibot.repos._core.version import Version

#: One page: the title it is filed under, and its wikitext.
Page = tuple[str, str]

#: Builds every page one repository is responsible for.
Writer = Callable[[Source], list[Page]]

#: Which repository each writer speaks for. The key is the repository's class
#: name, which is also the directory the pages go in, so a reader comparing a
#: directory against 3.0's finds it under the same name.
WRITERS: dict[str, Writer] = {
    "DropTableRepo": drop_tables.pages,
    "EnemyRepo": enemy.pages,
    "ItemRepo": item.pages,
    "GemShopItemRepo": shops.gem_shop,
    "NpcRepo": npc.pages,
    "AnvilRecipeRepo": recipes.pages,
    "SlabItemOrderRepo": shops.slab,
    "TrappingTrapBoxRepo": traps.pages,
    "WeeklyBossRepo": weekly_boss.pages,
}

#: Where the export records which of its pages are not for the wiki. At the top
#: of ``wikitext/`` rather than inside a tree: it is a record about the export,
#: and the trees below it hold pages and nothing else.
OMITTED = "_omitted.json"

#: Characters a filename cannot hold on Windows. A page title containing one is
#: a real wiki title and is not renamed here -- it is reported, because silently
#: writing it under a different name produces a file that uploads to the wrong
#: page.
UNSAFE = set('<>:"/\\|?*')


@dataclass
class WikiExport:
    """What one wikitext export produced."""

    #: ``wikitext/`` itself, which holds the trees and the records beside them.
    root: Path
    written: list[Path] = field(default_factory=list)
    #: Repositories with a writer whose sections this version does not have.
    absent: list[str] = field(default_factory=list)
    #: Titles that cannot be a filename, with the repository they came from.
    unfilable: list[tuple[str, str]] = field(default_factory=list)
    #: Page titles that are written here and are not for the wiki, and why.
    #: Recorded rather than skipped: the export is what a person diffs, and a
    #: page nobody uploads is still a page somebody may want to read.
    omitted: dict[str, str] = field(default_factory=dict)

    @property
    def pages(self) -> int:
        return len(self.written)

    @property
    def pages_root(self) -> Path:
        """The tree the entity pages go in, which is not where the records go."""
        return self.root / Tree.REPO.value


def export_wikitext(
    version: Version, root: Path, only: str | None = None
) -> WikiExport:
    """Write every wiki page this version has the data for.

    Args:
        version: The version to build from.
        root: The version's export root; pages go under its ``wikitext/``.
        only: Write just one repository's pages, by class name.

    Returns:
        What was written, and what could not be.

    Raises:
        KeyError: If ``only`` names a repository nothing writes pages for. A
            silent empty run would read as "this version has no such data".
    """
    names = [only] if only else list(WRITERS)
    if only is not None and only not in WRITERS:
        raise KeyError(f"No wiki pages are written for {only}")

    source = Source.for_version(version)
    export = WikiExport(root=root_of(root))

    for name in names:
        repo_class = _repository(name)
        if not repo_class(version).sections_present():
            export.absent.append(name)
            continue
        _write(export, name, WRITERS[name](source))
    export.omitted = omit.reasons(source)
    _record_omitted(export)
    return export


def _record_omitted(export: WikiExport) -> None:
    """Write the reasons beside the pages, for the uploader to read back.

    The uploader has only what the export left on disk -- it never rebuilds a
    model -- so the judgement has to travel with the pages rather than be made
    again from data it does not have.
    """
    export.root.mkdir(parents=True, exist_ok=True)
    (export.root / OMITTED).write_text(
        json.dumps(export.omitted, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _repository(name: str) -> type:
    from idleonwikibot.repos._core.registry import by_name

    found: type = by_name(name)
    return found


def _write(export: WikiExport, repository: str, pages: Iterable[Page]) -> None:
    folder = export.pages_root / repository
    folder.mkdir(parents=True, exist_ok=True)
    for title, text in pages:
        if UNSAFE & set(title):
            export.unfilable.append((repository, title))
            continue
        path = folder / f"{title}.txt"
        path.write_text(text, encoding="utf-8", newline="\n")
        export.written.append(path)
