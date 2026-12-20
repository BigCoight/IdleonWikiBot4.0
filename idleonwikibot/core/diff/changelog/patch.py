"""The changelog of one patch: its data pages and its logic pages."""

from __future__ import annotations

from idleonwikibot.core.diff.changelog.common import PAGE_LIMIT, VALUE_LIMIT
from idleonwikibot.core.diff.changelog.data_pages import data_pages
from idleonwikibot.core.diff.changelog.logic_pages import logic_pages
from idleonwikibot.core.diff.changelog.pages import PatchPages
from idleonwikibot.core.diff.data import ExportDiff
from idleonwikibot.core.diff.logic import LogicDiff
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names


def build(
    data: ExportDiff | None,
    logic: LogicDiff | None,
    old_version: str,
    new_version: str,
    limit: int | None = PAGE_LIMIT,
    value_limit: int | None = VALUE_LIMIT,
    names: Names = UNRESOLVED,
) -> PatchPages:
    """Every page of one patch.

    Either comparison may be missing -- a capture that never held the artefact
    cannot answer -- and a missing one contributes no pages rather than an empty
    one. A page that exists says something changed.

    Args:
        limit: Entries listed on one page before the rest become a count, or
            ``None`` for every entry: a page a person publishes lists them all.
        value_limit: How much of one value is shown, or ``None`` for all of it.
            The app and the terminal want the default; a page a person publishes
            wants ``None``, because a value cut on a page is not the value.
    """
    pages = PatchPages(old_version=old_version, new_version=new_version)
    if data is not None:
        pages.data = data_pages(data, limit, value_limit, names)
        pages.repositories = len(data.repos)
    if logic is not None:
        pages.logic = logic_pages(logic, limit)
        pages.unchanged_rules = logic.unchanged
        tally = logic.readings()
        pages.read, pages.raw, pages.whole = tally.read, tally.raw, tally.whole
    return pages
