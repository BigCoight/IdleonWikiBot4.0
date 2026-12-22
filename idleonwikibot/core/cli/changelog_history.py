"""The two things ``wiki-changes`` writes from every build at once: the list of builds, and the History."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.published import pacific_day, published
from idleonwikibot.core.wiki.changelog_page.titles import write_builds
from idleonwikibot.core.wiki.history import pages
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


def write_history(
    everything: Sequence[ArchivedVersion], new: ArchivedVersion, names: Source, root: Path, exported_root: Path,
) -> int:
    """The list of every build page written, and the History from every stored pair, up to ``new``.

    Args:
        everything: Every build, in build order.
        names: The newest build's repositories, which name the articles.
        root: The changelog tree written into.
    """
    order, dates = [one.label for one in everything], days_of(everything)
    listed = write_builds(root, exported_root, order, dates)
    print(f"  builds: {listed}")
    found = entities(new.data().values, names)
    upto = order[: order.index(new.label) + 1]
    pictured = next((one for one in reversed(upto) if _pictured(one, exported_root)), "")
    pairs, missing = read_pairs(exported_root, upto, found.titles(), pictured)
    for gap in missing:
        print(f"  History: NOT STORED {gap}: drawn without it")
    if not pairs:
        return fail("no stored pair to draw a History from")
    history = pages.histories(pairs, found, dates)
    written = pages.write(root / pages.FOLDER, history)
    print(f"  History: {len(pairs)} pair(s), {len(history.systems)} system article(s), {len(history.entities)} entities "
          f"in {len(written)} page(s) -> {root / pages.FOLDER}")
    return 0
