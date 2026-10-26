"""A comparison of two builds, built once and kept: the manifest rows and the asset previews."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.app import page_cache
from idleonwikibot.core.app.views.asset_previews import _asset_previews
from idleonwikibot.core.app.views.common import AssetPreview
from idleonwikibot.core.app.views.rederiving import (
    NeedsRederiving,
    Rederiving,
    comparable,
)
from idleonwikibot.core.diff.assets import AssetDiff, diff_assets
from idleonwikibot.core.diff.changelog.pages import PatchPages
from idleonwikibot.core.diff.sections import SectionDiff
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.report import Changelog, build_changelog


def _manifest_rows(version: ArchivedVersion) -> dict[str, dict[str, Any]]:
    """One capture's asset manifest, by path.

    The manifest and not the exported `AssetRepo`: it is what `diff_assets`
    already reads, it carries the kind and the content hash, and it is there
    for every capture the archive holds.
    """
    rows = version.read(Artefact.ASSETS)
    if not isinstance(rows, list):
        return {}
    return {
        str(row["id"]): row for row in rows if isinstance(row, dict) and row.get("id")
    }


#: Building one pair's comparison, measured on 1.21 to 1.22: 31.6 s.
SECONDS_TO_COMPARE = 35


@dataclass(frozen=True)
class Comparison:
    """One pair's comparison as the changelog pages draw it: built by a job, kept on disk."""

    changelog: Changelog
    asset_diff: AssetDiff | None
    asset_previews: list[AssetPreview]
    pages: PatchPages


def comparison_key(old: ArchivedVersion, new: ArchivedVersion, mode: str) -> str:
    return page_cache.key("changelog", old.entry.sha256, new.entry.sha256, mode)


def kept_comparison(
    archive: Archive, old_label: str | None, new_label: str | None
) -> tuple[Comparison, ArchivedVersion, ArchivedVersion, str]:
    """The pair's kept comparison; never built inside a request.

    Raises:
        NeedsRederiving: If the pair is behind, or its comparison is not kept
            yet; the page then runs the job that builds it.
        KeyError, ValueError: See :func:`comparable`.
    """
    old, new, mode = comparable(archive, old_label, new_label)
    held = page_cache.load(comparison_key(old, new, mode))
    if not isinstance(held, Comparison):
        raise NeedsRederiving(Rederiving(
            old.label, new.label, "this comparison is built once and kept",
            SECONDS_TO_COMPARE, rederive=False,
        ))
    return held, old, new, mode


def keep_comparison(archive: Archive, old: ArchivedVersion, new: ArchivedVersion, mode: str) -> Comparison:
    """Build the pair's comparison and keep it for the pages. The slow part, run by a job."""
    built = build_comparison(archive, old, new, mode)
    page_cache.store(comparison_key(old, new, mode), built)
    return built


def build_comparison(archive: Archive, old: ArchivedVersion, new: ArchivedVersion, mode: str) -> Comparison:
    """The pair's changelog, its asset comparison and previews, and its pages."""
    changelog = build_changelog(old, new, mode=mode)

    # `build_changelog` already ran this same comparison as one of its four.
    # A side-by-side needs the actual bytes, which its flattened text body
    # cannot carry, so this reruns `diff_assets` itself for the structured
    # result rather than inventing an image view from parsed text.
    asset_diff: AssetDiff | None = None
    previews: list[AssetPreview] = []
    inventory = changelog.result(Artefact.MANIFEST)
    sections = inventory if isinstance(inventory, SectionDiff) else None
    try:
        asset_diff = diff_assets(
            old.read(Artefact.ASSETS),
            new.read(Artefact.ASSETS),
            names=new.asset_names(),
            old_names=old.asset_names(),
            old_version=old.label,
            new_version=new.label,
        )
        old_rows = _manifest_rows(old)
        new_rows = _manifest_rows(new)
        previews = _asset_previews(
            archive,
            asset_diff.redrawn,
            old_rows,
            new_rows,
            new.label,
            sections,
        )
    except MissingArtefact:
        pass
    return Comparison(changelog, asset_diff, previews, changelog.pages())
