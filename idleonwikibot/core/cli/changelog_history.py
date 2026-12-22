"""The two things ``wiki-changes`` writes from every build at once: the list of builds, and the History."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.diff import stored_change
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.published import pacific_day, published, years
from idleonwikibot.core.wiki import changelog_notes
from idleonwikibot.core.wiki.changelog_page.titles import write_builds
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.core.wiki.errors import WikiError
from idleonwikibot.core.wiki.history import added, pages
from idleonwikibot.core.wiki.history.entities import entities
from idleonwikibot.core.wiki.history.pairs import read_pairs
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.paths import ARCHIVE_ROOT, OLD_ARCHIVE_ROOT
from idleonwikibot.views.picture_index import MissingIndex, PictureIndex


def build_order(archive: Archive) -> list[ArchivedVersion]:
    """Every archived build in build order: ``archive-old/``'s early-access builds,
    then the archive's own, so the pair across the renumbering (0.2.41 -> 1.00)
    is one pair like any other."""
    old = Archive(OLD_ARCHIVE_ROOT) if archive.root == ARCHIVE_ROOT and OLD_ARCHIVE_ROOT.is_dir() else None
    early = [old.open(entry) for entry in old.in_build_order()] if old is not None else []
    return [*early, *(archive.open(entry) for entry in archive.in_build_order())]


def days_of(everything: Sequence[ArchivedVersion]) -> dict[str, str | None]:
    """The day each build was published, by label, in build order."""
    return {one.label: pacific_day(published(one.entry)) for one in everything}


def _pictured(label: str, exported_root: Path) -> bool:
    try:
        PictureIndex.load(label, exported_root)
    except MissingIndex:
        return False
    return True


def _entries(published_in: dict[str, str], exported_root: Path, wiki: Wiki | None) -> changelog_notes.Entries:
    """The entries editors added, from the wiki, or as last read where this run does not read it.

    Raises:
        WikiError: If the wiki cannot be read.
    """
    folder = stored_change.root_of(exported_root).parent
    texts = changelog_notes.kept(folder) if wiki is None else changelog_notes.read(wiki, list(published_in.values()), folder)
    if texts is None:
        print("  entries by hand: NOT READ, and no run on this machine has read them; the History is without them")
        return changelog_notes.Entries()
    found = changelog_notes.entries(texts, published_in)
    print(f"  entries by hand: {len(found.added)}" + (", as last read from the wiki" if wiki is None else ""))
    return found


def write_history(
    everything: Sequence[ArchivedVersion], new: ArchivedVersion, names: Source, root: Path, exported_root: Path,
    wiki: Wiki | None = None,
) -> int:
    """The list of every build page written, and the History from every stored pair, up to ``new``.

    Args:
        everything: Every build, in build order.
        names: The newest build's repositories, which name the articles.
        root: The changelog tree written into.
        wiki: Where the entries editors added are read; ``None`` takes them as last read.
    """
    order, dates = [one.label for one in everything], days_of(everything)
    root.mkdir(parents=True, exist_ok=True)
    listed = write_builds(root, exported_root, order, dates)
    print(f"  builds: {listed}")
    found = entities(new.data().values, names)
    upto = order[: order.index(new.label) + 1]
    pictured = next((one for one in reversed(upto) if _pictured(one, exported_root)), "")
    pairs, missing = read_pairs(exported_root, upto, found.names, pictured)
    for gap in missing:
        print(f"  History: NOT STORED {gap}: drawn without it")
    if not pairs:
        return fail("no stored pair to draw a History from")
    history = pages.histories(pairs, found, dates)
    try:
        by_hand = _entries({label: year for label, year in years(dates).items() if label != order[0]}, exported_root, wiki)
    except WikiError as error:
        return fail(error)
    for one in [*by_hand.problems, *added.add(by_hand.added, history.systems, history.entities, pairs, dates)]:
        print(f"  ENTRY NOT ON A HISTORY {one}")
    written = pages.write(root / pages.FOLDER, history)
    print(f"  History: {len(pairs)} pair(s), {len(history.systems)} system article(s), {len(history.entities)} entities "
          f"in {len(written)} page(s) -> {root / pages.FOLDER}")
    return 0
