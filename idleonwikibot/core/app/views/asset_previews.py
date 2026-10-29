"""One changed asset shown both sides: an image, a font, or the third pane a rederived build adds."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from idleonwikibot.core.app.views.common import AssetPreview
from idleonwikibot.core.app.views.unrenderable import _unrenderable_preview
from idleonwikibot.core.diff import pictures
from idleonwikibot.core.diff.assets import AssetChange
from idleonwikibot.core.diff.sections import SectionDiff
from idleonwikibot.core.extract.images import NotAnImage, png_dimensions
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.images import picture_bytes
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord

# ----------------------------------------------------------------------
# changelog
# ----------------------------------------------------------------------


#: The suffix of a font's metrics. Its glyphs are the `.png` beside it, and
#: whether the two moved together is the news.
FONT_METRICS = ".fnt"


def image_cache() -> ImageCache:
    """The unpacked-image cache the app reads and fills.

    One accessor rather than an ``ImageCache()`` at each call site, so a test has
    a single thing to point somewhere harmless. Without it, a test that adds a
    blob to a temporary archive seeds the project's real cache with it, because
    the cache defaults to the project root while the archive does not.
    """
    return ImageCache()


def _blob_url(digest: str | None, suffix: str) -> str | None:
    return None if digest is None else f"/blob/{digest}{suffix}"


def _viewable(archive: Archive, digest: str | None, suffix: str) -> bool:
    """Whether this blob can actually be shown, established by decoding it.

    Decoding rather than checking the signature. Every blob in the frozen store
    is a gzip stream saved under a `.png` name, so a signature test
    on the stored bytes answers "no" for all 16,232 of them and a signature test
    on the unpacked bytes proves only that the first eight are right.
    """
    if digest is None:
        return False
    try:
        png_dimensions(picture_bytes(archive, image_cache(), digest, suffix))
    except (FileNotFoundError, ValueError, NotAnImage):
        return False
    return True


def _asset_previews(
    archive: Archive,
    redrawn: list[AssetChange],
    old_rows: dict[str, AssetRecord],
    new_rows: dict[str, AssetRecord],
    label: str,
    sections: SectionDiff | None,
) -> list[AssetPreview]:
    """One preview per redrawn asset, answered according to what it is.

    Args:
        old_rows: The previous capture's manifest rows, by path. Needed to say
            whether a font's glyphs moved as well as its metrics.
        new_rows: This capture's, which also carry the kind.
        label: The new capture's label, so the remedy for a picture this
            machine has not unpacked names the command that unpacks it.
        sections: The patch's own sections comparison. A `.mbs` table's change
            is reported there and nowhere else, so the note that says so reads
            it rather than counting anything a second time.
    """
    previews = []
    for change in redrawn:
        kind = new_rows[change.id].kind if change.id in new_rows else "IMAGE"
        if kind == "IMAGE":
            previews.append(
                _third_pane(
                    archive,
                    _image_preview(archive, change, label),
                    Path(change.id).suffix,
                )
            )
        elif Path(change.id).suffix == FONT_METRICS:
            # The companion glyph sheet is what is shown, so it is the pair
            # the third pane compares -- and on the three fonts this patch
            # only respaced it finds nothing moved, which is the note beside
            # it said a second way.
            previews.append(
                _third_pane(
                    archive,
                    _font_preview(archive, change, kind, old_rows, new_rows),
                    ".png",
                )
            )
        else:
            previews.append(_unrenderable_preview(change, kind, sections))
    return previews


def _image_preview(archive: Archive, change: AssetChange, label: str) -> AssetPreview:
    """A picture, shown beside its old self."""
    suffix = Path(change.id).suffix
    old_viewable = _viewable(archive, change.old_hash, suffix)
    new_viewable = _viewable(archive, change.new_hash, suffix)
    note = ""
    if not (old_viewable and new_viewable):
        note = (
            "No decodable copy of this picture on this machine. "
            f"`images --version {label}` unpacks it from the archived pak."
        )
    return AssetPreview(
        change=change,
        old_src=_blob_url(change.old_hash, suffix),
        new_src=_blob_url(change.new_hash, suffix),
        old_viewable=old_viewable,
        new_viewable=new_viewable,
        note=note,
    )


def _font_preview(
    archive: Archive,
    change: AssetChange,
    kind: str,
    old_rows: dict[str, AssetRecord],
    new_rows: dict[str, AssetRecord],
) -> AssetPreview:
    """A font's metrics, shown as the glyphs they measure.

    **Whether the two moved together is the news.** On one patch three of the
    six changed fonts are redrawn and three only respaced, and an ``<img>`` of
    the metrics file renders both as the same broken slot.
    """
    companion = str(Path(change.id).with_suffix(".png")).replace("\\", "/")
    old_hash = _hash_of(old_rows, companion)
    new_hash = _hash_of(new_rows, companion)
    if new_hash is None:
        note = "The font's metrics changed. No glyph sheet is archived beside it."
    elif old_hash != new_hash:
        note = "The font was redrawn: its metrics and its glyphs both moved."
    else:
        note = (
            "The font was respaced: its metrics moved and its glyphs did not, "
            "so the letters below are the same picture either side."
        )
    return AssetPreview(
        change=change,
        old_src=_blob_url(old_hash, ".png"),
        new_src=_blob_url(new_hash, ".png"),
        old_viewable=_viewable(archive, old_hash, ".png"),
        new_viewable=_viewable(archive, new_hash, ".png"),
        kind=kind,
        note=note,
    )


def _third_pane(
    archive: Archive, preview: AssetPreview, suffix: str
) -> AssetPreview:
    """One preview, with the third pane it can honestly carry.

    The side-by-side says a picture was redrawn and nothing about what the
    artist did to it. On `sprite-32-0.png` that is **134 changed pixels in a
    390x650 sheet** -- a change nobody finds by looking at two copies of the
    sheet, and the case this pane exists for.

    **A pair that is not the same size gets no pane**, and says so. One case
    in nineteen on 1.20b -> 1.20d, `font-734.png` at 970x1274 against
    1024x1348, and it is the one that must not lie: scaling one side to match
    would draw a difference across the whole picture.

    The count is computed here and the picture is drawn by the `/diff` route,
    which is 0.24s across all 23 pairs of one patch against a page that takes
    2.66s to build -- and eighteen pictures inlined as `data:` URIs would be
    1.5 MB of base64 in one document that nothing could cache.
    """
    if not preview.comparable:
        return preview
    old_digest = str(preview.old_src).rsplit("/", 1)[-1].rsplit(".", 1)[0]
    new_digest = str(preview.new_src).rsplit("/", 1)[-1].rsplit(".", 1)[0]
    cache = image_cache()
    try:
        found = pictures.compare(
            picture_bytes(archive, cache, old_digest, suffix),
            picture_bytes(archive, cache, new_digest, suffix),
        )
    except pictures.Unalignable as error:
        return replace(preview, aligned=False, pixels=str(error))
    except (FileNotFoundError, ValueError, NotAnImage, OSError):
        # `_viewable` decoded both of these a moment ago, so this is a blob
        # that went away between the two reads. No pane, and no claim about
        # what is in a picture nothing can open.
        return preview
    return replace(
        preview,
        diff_src=f"/diff/{old_digest}/{new_digest}{suffix}",
        pixels=found.describe(),
    )


def _hash_of(rows: dict[str, AssetRecord], path: str) -> str | None:
    """The packed hash of the file at ``path``; none where the capture lists no such file or no hash."""
    row = rows.get(path)
    if row is None:
        return None
    return row.hash
