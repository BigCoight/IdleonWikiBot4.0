"""Build the data each page needs, without the ``http.server`` glue around it.

Kept apart from :mod:`app.server` so the meat of the app is plain functions
over an :class:`~store.archive.Archive` -- callable from a test with a temporary
archive, no server started and no HTTP involved. Every function here calls
straight into the same modules the CLI does; nothing recomputes game data.
"""

from __future__ import annotations

import re
import string
from collections import defaultdict
from dataclasses import asdict, dataclass, field, replace
from pathlib import Path
from typing import Any
from urllib.parse import quote

from idleonwikibot import paths
from idleonwikibot.core.app import page_cache
from idleonwikibot.core.app.crossref import (
    repositories_by_section,
    rules_reading,
    section_index,
)
from idleonwikibot.core.diff import pictures
from idleonwikibot.core.diff.assets import AssetChange, AssetDiff, diff_assets
from idleonwikibot.core.diff.changelog.pages import Page, PatchPages
from idleonwikibot.core.diff.presentation import words
from idleonwikibot.core.diff.sections import SectionDiff
from idleonwikibot.core.diff.whole import MarkedRow
from idleonwikibot.core.extract.images import NotAnImage, png_dimensions
from idleonwikibot.core.logic.highlight import (
    Destination,
    Kind,
    classify,
    cut,
    to_app,
)
from idleonwikibot.core.logic.layout import wrap as lay_out
from idleonwikibot.core.logic.markdown import WRAP
from idleonwikibot.core.logic.residue import residue
from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.naming.verdicts import BAND_MEANING
from idleonwikibot.core.store.archive import Archive, ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.images import picture_bytes
from idleonwikibot.core.store.rederive import SECONDS_PER_BUILD, needs_rederiving
from idleonwikibot.core.store.rederived_cache import read_pair
from idleonwikibot.core.store.report import (
    AT_THE_TIME,
    REDERIVED,
    Changelog,
    build_changelog,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.registry import by_name


def _default_version(archive: Archive, artefact: Artefact) -> ArchivedVersion:
    """The newest **build** that actually holds this artefact.

    Build order, not capture order, and the difference is not academic: 48
    builds recovered from Steam and re-captured in one afternoon put the
    register in the order ``1.20b, 1.20, 1.20a, 1.19b ... 1.00``, whose last row
    is the *oldest* build. Reading ``reversed(archive.entries())`` therefore
    defaults a browser to **1.00** while the picker beside it lists 1.20b first.

    A bare command means the newest capture, so a page that means the oldest by
    the same word is the app and the CLI disagreeing about which build is on
    screen. ``in_build_order`` is the archive's answer to this and is what the
    changelog reads.

    Raises:
        MissingArtefact: If nothing in the archive holds it.
    """
    for entry in reversed(archive.in_build_order()):
        version = archive.by_label(entry.label)
        if version.holds(artefact):
            return version
    raise MissingArtefact(
        f"No capture in the archive holds {artefact.filename}. "
        f"It is written by:\n    {artefact.produced_by('<a version>')}"
    )


def picker_versions(archive: Archive) -> list[VersionEntry]:
    """Every capture, newest **build** first, for a version picker.

    **Capture order is not build order.** 48 builds recovered from Steam and
    re-captured in one afternoon put the register in the order ``1.20b, 1.20,
    1.20a ... 1.00``, so a picker showing capture order puts the two newest
    builds at the *bottom* of the list, under ``1.00``.

    One function rather than four call sites, because four answers to *what
    order are the versions in* is how the app comes to disagree with itself:
    a default version fixed to build order and a picker beside it that is not.
    Every list of captures the app shows a person comes through here, and
    nothing under ``core/app/`` calls :meth:`Archive.entries` -- a count taken
    off this list is the same count.

    **Never a sort on the label.** The developer renumbered, so ``1.19`` is
    newer than ``2.35``; :meth:`Archive.in_build_order` reads the order
    ``overrides/archive/versions.toml`` records for exactly that reason. A
    label sort looks right only because no ``2.x`` capture exists today.
    """
    return list(reversed(archive.in_build_order()))


def resolve_label(archive: Archive, label: str | None, artefact: Artefact) -> str:
    """Which capture a rule- or data-browser request means, without loading it.

    Used by the app's page shells (which only need a label and the version
    list for the picker) and by the context builders below (which go on to load
    the artefact itself) alike, so a version is picked exactly once per request.

    Raises:
        MissingArtefact: If ``label`` is omitted and no capture holds this
            artefact at all.
        KeyError: If ``label`` names a capture that is not in the archive.
    """
    if label:
        archive.by_label(label)  # validates early; raises KeyError if unknown
        return label
    return _default_version(archive, artefact).label


def _all_sections(version: ArchivedVersion) -> frozenset[str]:
    manifest = version.read(Artefact.MANIFEST)
    return frozenset(
        row["name"]
        for row in manifest.get("sections", [])
        if row.get("status") == "extracted"
    )


def _load_records(version: ArchivedVersion) -> tuple[dict[str, RuleRecord], bool]:
    """A capture's rules, and whether it carries Uses/Reads/Inputs.

    ``detailed`` is False for an older capture, whose saved rules are bare
    formulas, so the page can say why those fields are empty instead of leaving
    a reader to wonder whether the rule truly calls nothing.
    """
    raw: dict[str, Any] = version.read(Artefact.RULES)
    detailed = any(isinstance(value, dict) for value in raw.values())
    records = {name: RuleRecord.from_json(value) for name, value in raw.items()}
    return records, detailed


# ----------------------------------------------------------------------
# changelog
# ----------------------------------------------------------------------


#: The suffix of a font's metrics. Its glyphs are the `.png` beside it, and
#: whether the two moved together is the news.
FONT_METRICS = ".fnt"

#: The `.mbs` tables the game's own names come out of: what each one is, and
#: the extracted section it decodes into.
#:
#: **The section is where its change is reported**, and the sections comparison
#: at the top of the same page is the one that reports it. Two of the three do
#: have a parser -- `extract.mbs_resources` and `extract.scenes` -- so a note
#: saying they have none is false, and the four documents under `reports/` are
#: naming worklists written from a single capture and cannot say what moved
#: between two whatever they are linked from.
#:
#: An empty section name means nothing decodes this table at all, which is the
#: honest answer for `behaviors.mbs`: no module reads it and neither capture's
#: manifest holds a section for it.
TABLES = {
    "resources": (
        "the table the numbered sprites, backgrounds and sounds get their "
        "names from",
        "_resources",
    ),
    "scenes": (
        "the table of every scene, which is where a `scene-<n>.mbs` gets its "
        "map name",
        "_scenes",
    ),
    "behaviors": ("one of the game's own Stencyl tables", ""),
}

#: `scene-3` out of `assets/data/scene-3.mbs`. One scene, and three characters
#: away from `scenes.mbs`, which is the table all of them are named in. The two
#: are told apart where a reader meets them: an entry for one opens *Scene 3*
#: and an entry for the other opens *the table of every scene*.
SCENE_FILE = re.compile(r"^scene-(\d+)$")


@dataclass(frozen=True, slots=True)
class AssetPreview:
    """One redrawn asset, and what can honestly be shown for it.

    **Only an IMAGE gets a side-by-side of itself.** Eleven of one patch's
    thirty redrawn assets are not pictures -- six font metric files and five
    ``.mbs`` tables -- and an ``<img>`` for one of those renders as a broken
    slot that loses the news. Each kind has an answer this project already
    holds:

    * a **font** is shown as its companion ``.png``, and says whether the
      glyphs moved or only the spacing did. Both are patch facts and they are
      different ones;
    * a **scene** is named. ``_scenes.json`` knows ``scene-78`` is
      ``xSpaceaaTown``, which is news a reader can act on where the filename is
      not. It cannot be rendered -- a scene is a few hundred bytes of binary
      and there is no parser for it;
    * a **table** names the extracted section it decodes into, because that
      section is where its change is actually reported -- by the sections
      comparison at the top of the same page.

    Where a picture genuinely cannot be shown, :attr:`note` gives the true
    reason and the remedy. **Never a task number**: a reader cannot act on one.
    """

    change: AssetChange
    old_src: str | None
    new_src: str | None
    #: False when nothing on this machine holds a decodable picture for it.
    old_viewable: bool
    new_viewable: bool
    #: The game's own kind for this file: IMAGE, TEXT, BINARY, SOUND, MUSIC.
    kind: str = "IMAGE"
    #: What to say for a file that is not a picture, or for a picture this
    #: machine cannot unpack. Empty for an image that shows.
    note: str = ""
    #: The third pane: the newer picture with every changed pixel painted.
    #: None where there is no pair to compare, or where the two are different
    #: sizes -- and then :attr:`aligned` is False and :attr:`pixels` says why.
    diff_src: str | None = None
    #: What the third pane found. Empty where there is none.
    pixels: str = ""
    #: False only where both sides are viewable and cannot be laid over each
    #: other. **The picture does not lie**: stretching one side to match
    #: fabricates a difference across the whole of it, so the pane says it
    #: cannot be aligned instead of showing one.
    aligned: bool = True

    @property
    def is_image(self) -> bool:
        """Whether the side-by-side is of the changed file itself."""
        return self.kind == "IMAGE"

    @property
    def shows_companion(self) -> bool:
        """Whether the side-by-side is of something beside the changed file."""
        return self.kind != "IMAGE" and (self.old_viewable or self.new_viewable)

    @property
    def comparable(self) -> bool:
        """Whether there are two pictures here at all to put against each other."""
        return self.old_viewable and self.new_viewable


@dataclass(frozen=True, slots=True)
class ChangelogContext:
    changelog: Changelog
    #: None when the capture pair has no comparable asset list.
    asset_diff: AssetDiff | None
    asset_previews: list[AssetPreview]
    versions: list[VersionEntry]
    #: The patch split into a page per repository and per logic function. The
    #: index lists them; `/changelog/<kind>/<slug>` serves one.
    pages: PatchPages


#: Entities in one column before they all start folded. A column of ten open
#: cards is a page a reader takes in; `AssetRepo` brings 79 new rows to one
#: column and `ArmoryUpgradeRepo` 29 changed ones, and open, either of those is
#: a wall with no shape. A folded card still says how many fields are in it, so
#: nothing is hidden by folding -- only unopened.
OPEN_UNDER = 10


@dataclass(frozen=True, slots=True)
class PageContext:
    """One repository's or one function's own page."""

    page: Page
    pages: PatchPages
    old_label: str
    new_label: str
    #: Which of the two questions this page's numbers answer. See
    #: :data:`store.report.AT_THE_TIME`. On the page, because a repository page
    #: is linked from elsewhere and read on its own.
    mode: str

    @property
    def rederived(self) -> bool:
        return self.mode == REDERIVED
    #: Rule name -> that rule, marked *and* drawn in its kinds. Built on the
    #: server, because a second classifier in the page's script would disagree
    #: with this one about what a token is and nothing would fail when it did.
    #: Empty for a repository page, which has no rules on it.
    marked: dict[str, str] = field(default_factory=dict)
    #: See :data:`OPEN_UNDER`. On the context rather than in the template so a
    #: test can state the rule instead of reading it out of markup.
    open_under: int = OPEN_UNDER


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
    old_rows: dict[str, dict[str, Any]],
    new_rows: dict[str, dict[str, Any]],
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
        kind = str(new_rows.get(change.id, {}).get("kind", "IMAGE"))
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
    old_rows: dict[str, dict[str, Any]],
    new_rows: dict[str, dict[str, Any]],
) -> AssetPreview:
    """A font's metrics, shown as the glyphs they measure.

    **Whether the two moved together is the news.** On one patch three of the
    six changed fonts are redrawn and three only respaced, and an ``<img>`` of
    the metrics file renders both as the same broken slot.
    """
    companion = str(Path(change.id).with_suffix(".png")).replace("\\", "/")
    old_hash = old_rows.get(companion, {}).get("hash")
    new_hash = new_rows.get(companion, {}).get("hash")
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


def _size_sentence(change: AssetChange) -> str:
    """What the two byte counts are worth saying, which is not always both.

    **The same number printed twice is not evidence.** `scene-3.mbs` reads
    1,324 bytes on both sides of one patch, and *"1,324 bytes before and 1,324
    after"* under a sentence saying it changed reads as a page that is broken.
    Equal counts say something real -- the file was rewritten at the same
    length, so whatever moved is inside it -- and that is what is said instead.
    The terminal already suppresses the pair here (`diff.assets` prints it only
    ``if change.size_change``); this is the same fact said in words.
    """
    if change.old_bytes == change.new_bytes:
        return (
            f"Still {change.new_bytes:,} bytes, so the size did not move and "
            f"the change is inside."
        )
    return f"{change.old_bytes:,} bytes before and {change.new_bytes:,} after."


def _section_sentence(section: str, sections: SectionDiff | None) -> str:
    """What the sections comparison on this same page says about one section.

    Read off the comparison that already ran rather than by counting anything
    again: a second answer to *how many entries did `_scenes` have* is a second
    thing that can disagree with section 1 six inches above it.
    """
    if sections is None:
        return f"It is decoded into the `{section}` section."
    for name, was, now in sections.resized:
        if name == section:
            return (
                f"It is decoded into the `{section}` section, which the "
                f"sections comparison above reports: {was:,} entries before "
                f"and {now:,} after."
            )
    if section in sections.added:
        return f"It is decoded into the `{section}` section, which is new in this build."
    if section in sections.removed:
        return f"It was decoded into the `{section}` section, which this build no longer has."
    return (
        f"It is decoded into the `{section}` section, which the sections "
        f"comparison above holds at the same size either side -- so what "
        f"moved is inside a record rather than a record arriving or leaving."
    )


def _unrenderable_preview(
    change: AssetChange, kind: str, sections: SectionDiff | None
) -> AssetPreview:
    """A file with no picture in it: say what it is and what changed.

    Args:
        sections: The patch's own sections comparison, which is where a table's
            change is actually reported. None when that comparison could not be
            made, and then the note names the section without claiming a count.
    """
    stem = Path(change.id).stem
    if stem in TABLES:
        what, section = TABLES[stem]
        where = (
            _section_sentence(section, sections)
            if section
            else (
                "Nothing here decodes it -- it produces no section -- so that "
                "it changed is all this build can say about it."
            )
        )
        return AssetPreview(
            change=change,
            old_src=None,
            new_src=None,
            old_viewable=False,
            new_viewable=False,
            kind=kind,
            note=f"`{stem}.mbs` is {what}. {where}",
        )
    if (scene := SCENE_FILE.match(stem)) is not None:
        named = f"Scene {int(scene.group(1))}"
        if change.name:
            named += f", {change.name}"
        return AssetPreview(
            change=change,
            old_src=None,
            new_src=None,
            old_viewable=False,
            new_viewable=False,
            kind=kind,
            note=(
                f"{named}. {_size_sentence(change)} There is no parser for a "
                f"single scene, so what moved cannot be shown."
            ),
        )
    named = change.name or stem
    return AssetPreview(
        change=change,
        old_src=None,
        new_src=None,
        old_viewable=False,
        new_viewable=False,
        kind=kind,
        note=(
            f"{named} changed: {kind.lower()} data with no parser. "
            f"{_size_sentence(change)} What moved inside it cannot be shown."
        ),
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


@dataclass(frozen=True, slots=True)
class Rederiving:
    """A comparison whose re-derivation has to be built before it can be shown."""

    old_label: str
    new_label: str
    #: Which side is behind and what this code writes, in one sentence.
    why: str
    #: Roughly how long the build will take, in seconds. Measured, and shown as
    #: an estimate: the three stages are unequal enough that counting them would
    #: fill a bar at a rate unrelated to the wait.
    seconds: int
    #: False when the builds are already re-derived and only the comparison
    #: itself is to be built and kept.
    rederive: bool = True


class NeedsRederiving(Exception):
    """This pair has no usable re-derivation cached, so the page must build one."""

    def __init__(self, pending: Rederiving) -> None:
        super().__init__(pending.why)
        self.pending = pending


def comparable(
    archive: Archive, old_label: str | None, new_label: str | None
) -> tuple[ArchivedVersion, ArchivedVersion, str]:
    """The pair a comparison page should draw, and which question it answers.

    **The app never runs the pipeline inside a request.** A re-derivation is
    minutes and 124 MB per build, and a second route into the pipeline would not
    hold the one-run-at-a-time lock in `app.runner`, so a page view could
    interleave with an `update` writing into `archive/`. So this serves the
    cache, which answers in milliseconds, and raises where the cache cannot --
    leaving the route to run the real command through the runner that does hold
    the lock, and to show the page while it does.

    Raises:
        NeedsRederiving: If the pair is behind and nothing usable is cached.
        KeyError, ValueError: See `store.archive.Archive.resolve_pair`.
    """
    old, new = archive.resolve_pair(old_label, new_label)
    why = needs_rederiving((old, new))
    if why is None:
        return old, new, AT_THE_TIME
    ready = read_pair(archive, (old, new))
    if ready is None:
        raise NeedsRederiving(
            Rederiving(old.label, new.label, why, SECONDS_PER_BUILD * 2)
        )
    return ready[0], ready[1], REDERIVED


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


def changelog_context(
    archive: Archive, old_label: str | None, new_label: str | None
) -> ChangelogContext:
    """Everything the changelog page shows for one pair of captures, from the kept comparison.

    Raises:
        NeedsRederiving, KeyError, ValueError: See :func:`kept_comparison`.
    """
    held, _old, _new, _mode = kept_comparison(archive, old_label, new_label)
    return ChangelogContext(
        changelog=held.changelog,
        asset_diff=held.asset_diff,
        asset_previews=held.asset_previews,
        versions=picker_versions(archive),
        pages=held.pages,
    )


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


def changelog_page_context(
    archive: Archive, old_label: str | None, new_label: str | None, kind: str, slug: str
) -> PageContext:
    """One page of a changelog, for a repository or a logic function.

    Raises:
        KeyError: If the pair has no such page. The server turns that into a
            404, which is the honest answer -- a page exists exactly when
            something changed, so asking for one that does not is asking about
            a repository this patch did not touch.
        NeedsRederiving, ValueError: See :func:`comparable`. Drawn from the same
            pair as the index, so a page and the index it was linked from can
            never be answering different questions.
    """
    held, old, new, mode = kept_comparison(archive, old_label, new_label)
    pages = held.pages
    page = pages.find(kind, slug)
    if page is None:
        raise KeyError(f"{new.label} has no {kind} page for {slug!r}")
    # The same destination the rule browser links table reads to, so the two
    # surfaces that draw a rule draw the same rule -- highlighted the same way
    # and reaching the same places. None where this capture kept no manifest,
    # and then a table read is drawn like any other and links nowhere.
    where = _section_destination(new) if new.holds(Artefact.MANIFEST) else None
    return PageContext(
        page=page,
        pages=pages,
        old_label=old.label,
        new_label=new.label,
        mode=mode,
        marked={
            rule.name: marked_rule_html(rule.rule, where)
            for rule in page.rules
            if rule.rule
        },
    )


# ----------------------------------------------------------------------
# a rule, drawn in its kinds
# ----------------------------------------------------------------------


#: What each :class:`Kind` is, and a token that really is one.
#:
#: **The key is generated from the enum**, so a kind added to
#: :mod:`logic.highlight` and not described here raises rather than quietly
#: going unlisted -- see :func:`colour_key`. A key that silently omits a colour
#: the page draws is worse than no key: the reader concludes the colour means
#: nothing.
#:
#: Each sample is put through the same :func:`classify` the page uses, so the
#: swatch beside a name is drawn by the classifier rather than by a colour
#: typed in twice. A sample that stopped being its own kind is a test failure.
KIND_WORDS: dict[Kind, tuple[str, str]] = {
    Kind.KEYWORD: ("The language the rules are written in.", "if"),
    Kind.OURS: (
        "This project's own words, and nobody else's -- `then`, and "
        "`is set` / `is not set` as one phrase.",
        "then",
    ),
    Kind.INVENTED: (
        "A name this project made up: a loop counter, the compiler's scratch "
        "register, a hoisted read. The game's own `t` and `i` are not these.",
        "index",
    ),
    Kind.SAVE: ("A read of the player's save.", "save.Meals"),
    Kind.CACHE: ("A read of the game's own working cache.", "cache.DNSM"),
    Kind.TABLE: (
        "A read of a table the game ships. On this page it is a link to the "
        "repositories built from that section.",
        "CustomLists.Research",
    ),
    Kind.CALL: ("A function the rule calls.", "floor(1)"),
    Kind.NUMBER: ("A number the build ships.", "42"),
    Kind.STRING: ("A string the build ships, quotes included.", '"GODSHARD_SET"'),
    Kind.ANNOTATION: (
        "The name behind a slot the atlas has **confirmed**. Drawn to be read: "
        "it is what the naming work paid for.",
        "save.PlayerStuff[71 = Dungeon XP]",
    ),
    Kind.PROPOSAL: (
        "A name **nobody has confirmed**. Drawn like a note in the margin, "
        "because that is what it is.",
        "save.Meals[0 ?Meal levels]",
    ),
    Kind.MARKER: (
        "The `=` or `?` of an annotation, and the difference between a slot "
        "the atlas agreed to and a name nobody has.",
        "save.PlayerStuff[71 = Dungeon XP]",
    ),
    Kind.SPAN: ("A resolved run of slots.", "save.TowerInfo[9..17]"),
    Kind.COMMENT: ("A note the renderer added.", "# a note"),
    Kind.OPERATOR: ("Arithmetic and comparison.", "a + b"),
    Kind.PUNCTUATION: ("Brackets and commas.", "(a)"),
    Kind.PLAIN: (
        "Named by nothing above, and drawn as nothing -- the game's own "
        "parameter letters and engine residue. A kind the classifier cannot "
        "name renders plain rather than guessing.",
        "t",
    ),
}


@dataclass(frozen=True, slots=True)
class KindSwatch:
    """One row of the colour key: what a kind is, drawn as itself."""

    name: str
    what: str
    #: The sample through the same classifier and the same renderer the rule
    #: above it went through. Not a colour named twice.
    sample_html: str


def colour_key() -> list[KindSwatch]:
    """Every kind a rule is drawn in, in the enum's own order.

    There are seventeen, and without a key three colour systems share the page
    with nothing saying which is which.

    Raises:
        KeyError: If :class:`Kind` has gained a member :data:`KIND_WORDS` does
            not describe. Loud rather than silent: a key that lists sixteen of
            seventeen colours teaches a reader that the seventeenth means
            nothing.
    """
    return [
        KindSwatch(
            name=words(kind.value),
            what=KIND_WORDS[kind][0],
            sample_html=to_app(classify(KIND_WORDS[kind][1])),
        )
        for kind in Kind
    ]


def marked_rule_html(rows: tuple[MarkedRow, ...], where: Destination | None) -> str:
    """One changed rule, marked *and* drawn in its kinds, as a `<pre>` body.

    The changelog is where a rule is read most, and drawn there as plain text
    the diff stripe is the only colour on the page.

    **The line is classified whole and then cut at the marks**, never the other
    way round: a mark covers a slice and does not respect a token -- half of
    `cache.DNSM.SailzCR` can sit inside a changed run -- so a run classified on
    its own would see `cache.DNSM.Sai` and call it nothing.

    **What moved and what a token is are said in different languages**, which
    is what stops a green `cache.` read being taken for an added line. A mark
    is weight, slant, strikethrough, a wash behind the run and a gutter down
    the line; a kind is the colour of the text. Neither borrows the other's
    device, so the three systems on this page -- and phase 5's changed pixel --
    stay three.

    Built here and not in the page's script, for the reason `formula_html` is:
    a second classifier written in JavaScript would disagree with this one
    about what a token is, and nothing would fail when it did.
    """
    return "\n".join(_marked_line_html(row, where) for row in rows)


def _marked_line_html(row: MarkedRow, where: Destination | None) -> str:
    """One line of a marked rule: its runs, and the gutter its state earns."""
    if row.elided:
        return f'<span class="elided">… {row.elided} unchanged lines</span>'
    runs = cut(classify(row.text), [len(span.text) for span in row.spans])
    body = "".join(
        f'<span class="{span.state}">{to_app(run, where)}</span>'
        if span.changed
        else to_app(run, where)
        for span, run in zip(row.spans, runs, strict=True)
    )
    marked = [span.state for span in row.spans if span.changed]
    return f'<span class="line line-{marked[0] if marked else "same"}">{body}</span>'


# ----------------------------------------------------------------------
# rule browser
# ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class RuleView:
    """One rule, with everything the rule browser can show about it."""

    name: str
    function: str
    key: str
    formula: str
    calls: list[str]
    state: list[str]
    params: list[str]
    residue: list[str] = field(default_factory=list)
    follows_on_to: list[str] = field(default_factory=list)
    #: The same formula, highlighted, with every table read that has a
    #: destination turned into a link. Built here rather than in the page's
    #: script: a second classifier written in JavaScript would disagree with
    #: this one about what a token is, and nothing would fail when it did.
    formula_html: str = ""


@dataclass(frozen=True, slots=True)
class RuleBrowserContext:
    label: str
    versions: list[VersionEntry]
    rules: list[RuleView]
    #: False when this capture saved bare formulas -- see `_load_records`.
    detailed: bool


#: `ArbitraryCode("CrystalSpawn")` -- the same shape `logic.markdown._cross_links`
#: matches, kept in step with it: both exist to say "this rule leads to that one".
_CALL = re.compile(r'\b(\w+)\("([^"]+)"\)')


def _known_rules(records: dict[str, RuleRecord]) -> dict[str, set[str]]:
    known: dict[str, set[str]] = defaultdict(set)
    for name in records:
        function, _, key = name.partition(".")
        known[function].add(key)
    return known


def _follows_on_to(formula: str, known: dict[str, set[str]]) -> list[str]:
    found = {
        f"{function}.{key}"
        for function, key in _CALL.findall(formula)
        if key in known.get(function, ())
    }
    return sorted(found)


def repositories_for_section(
    archive: Archive, label: str, section: str | None
) -> list[str]:
    """Every repository built from one section, for the page a click lands on.

    Empty for no section asked about, and empty for a section nothing is built
    from -- the page says which of the two it is, because *"nothing reads
    this"* and *"you did not ask"* are different answers.
    """
    if not section:
        return []
    version = archive.by_label(label)
    if not version.holds(Artefact.MANIFEST):
        return []
    return repositories_by_section(_all_sections(version)).get(section, [])


def _section_destination(version: ArchivedVersion) -> Destination | None:
    """Where a table read in this capture's rules points, or nothing.

    The destination is the **section**, never one of its repositories.
    ``CustomLists.Research`` is built into three, and sending a click at one of
    them would be a confident wrong answer in the one form a reader goes and
    checks. ``/data?section=Research`` lists the three, and lists one where
    there is one.

    A section no repository is built from gets no link at all -- eight of the
    84 the rules read -- because a dead link is worse than none.
    """
    if not version.holds(Artefact.MANIFEST):
        return None
    known = repositories_by_section(_all_sections(version))
    label = quote(version.label)

    def where(section: str) -> str | None:
        if section not in known:
            return None
        return f"/data?version={label}&section={quote(section)}"

    return where


def rule_browser_context(archive: Archive, label: str | None) -> RuleBrowserContext:
    """Every rule of one capture, ready for client-side search and filtering.

    Raises:
        MissingArtefact: If no capture holds a rule set (``label`` given) or
            none in the whole archive does (``label`` omitted).
        KeyError: If ``label`` names a capture that is not in the archive.
    """
    version = archive.by_label(resolve_label(archive, label, Artefact.RULES))
    records, detailed = _load_records(version)
    known = _known_rules(records)
    where = _section_destination(version)
    rules = []
    for name, record in sorted(records.items()):
        formula = lay_out(record.formula, deep=True, width=WRAP)
        rules.append(
            RuleView(
                name=name,
                function=name.partition(".")[0],
                key=name.partition(".")[2],
                formula=formula,
                calls=record.calls,
                state=record.state,
                params=record.params,
                residue=residue(record.formula),
                follows_on_to=_follows_on_to(record.formula, known),
                formula_html="\n".join(
                    to_app(classify(line), where) for line in formula.splitlines()
                ),
            )
        )
    return RuleBrowserContext(
        label=version.label,
        versions=picker_versions(archive),
        rules=rules,
        detailed=detailed,
    )


# ----------------------------------------------------------------------
# data browser
# ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class DataBrowserContext:
    label: str
    versions: list[VersionEntry]
    #: Every repository this capture holds, as its "Category/RepoName" key.
    repos: list[str]
    selected: str | None
    rows: dict[str, Any] | None
    #: Rules reading a section the selected repository is built from, sorted.
    #: Empty when nothing links, or when this capture has no rule set to check.
    linked_rules: list[str]


def _repo_class(key: str) -> type[Repository[Any]] | None:
    try:
        return by_name(key.rsplit("/", 1)[-1])
    except KeyError:
        return None


def _crossref(version: ArchivedVersion) -> tuple[dict[str, set[str]], frozenset[str]] | None:
    """The section->rules index for one capture, or None if it cannot be built.

    Built once and shared by every repository that wants it: the section index
    is the expensive part (a pass over every rule), and it does not change
    depending on which repository is asking.
    """
    if not (version.holds(Artefact.RULES) and version.holds(Artefact.MANIFEST)):
        return None
    records, _ = _load_records(version)
    all_sections = _all_sections(version)
    return section_index(records, all_sections), all_sections


def linked_rules(version: ArchivedVersion, repo_key: str) -> list[str]:
    """Rules reading a section this repository ("Category/RepoName") is built from."""
    repo_class = _repo_class(repo_key)
    crossref = _crossref(version)
    if repo_class is None or crossref is None:
        return []
    by_section, all_sections = crossref
    return sorted(rules_reading(repo_class, by_section, all_sections))


def linked_rules_by_repo(archive: Archive, label: str) -> dict[str, list[str]]:
    """`linked_rules`, for every repository in one capture at once.

    Used for the data browser's `/api/data/<label>/links` endpoint: a browser
    is choosing between 61 repositories client-side, and computing the section
    index once here beats recomputing it on 61 separate requests.
    """
    version = archive.by_label(label)
    data: dict[str, Any] = version.read(Artefact.DATA)
    repo_classes = {key: _repo_class(key) for key in data}
    crossref = _crossref(version)
    if crossref is None:
        return {key: [] for key in data}
    by_section, all_sections = crossref
    return {
        key: sorted(rules_reading(cls, by_section, all_sections)) if cls else []
        for key, cls in repo_classes.items()
    }


def data_browser_context(
    archive: Archive, label: str | None, repo: str | None
) -> DataBrowserContext:
    """One capture's exported data, and which repository (if any) is open.

    Raises:
        MissingArtefact: If no capture holds exported data (``label`` given) or
            none in the whole archive does (``label`` omitted).
        KeyError: If ``label`` names a capture that is not in the archive.
    """
    version = archive.by_label(resolve_label(archive, label, Artefact.DATA))
    data: dict[str, Any] = version.read(Artefact.DATA)
    repos = sorted(data)
    selected = repo if repo in data else None
    return DataBrowserContext(
        label=version.label,
        versions=picker_versions(archive),
        repos=repos,
        selected=selected,
        rows=data.get(selected) if selected else None,
        linked_rules=linked_rules(version, selected) if selected else [],
    )


@dataclass(frozen=True, slots=True)
class Release:
    """One base version and every capture of it, newest build first.

    The front page listed 49 flat rows in a table designed for seven. Grouping
    them is not a presentation convenience: the groups are the game's own. Every
    hotfix's bundle states its base version -- measured across the whole
    archive, 28 of 49 labels agree with their bundle via the suffix and none
    disagree -- so `1.20`, `1.20a` and `1.20b` really are three builds of one
    release, and saying so is saying what the data says.
    """

    #: `1.20`, the base the labels share.
    base: str
    #: Its captures, newest build first.
    captures: list[VersionEntry]

    @property
    def newest(self) -> VersionEntry:
        return self.captures[0]

    @property
    def count(self) -> int:
        return len(self.captures)


def _base_of(label: str) -> str:
    """`1.20b` -> `1.20`; anything else is its own base.

    The trailing letters only. A label the scheme does not fit -- a bare hash,
    from a capture nobody has named -- groups alone rather than being forced
    under a neighbour: a wrong grouping would claim two builds are one
    release.
    """
    stripped = label.rstrip(string.ascii_lowercase)
    return stripped if stripped and stripped != label else label


def releases(archive: Archive) -> list[Release]:
    """Every capture, grouped by release, newest release first.

    Build order throughout, never capture order -- see `picker_versions`,
    which is the app's one answer to what order a list of captures is in.
    """
    ordered = picker_versions(archive)
    grouped: dict[str, list[VersionEntry]] = {}
    for entry in ordered:
        grouped.setdefault(_base_of(entry.label), []).append(entry)
    return [Release(base=base, captures=rows) for base, rows in grouped.items()]


@dataclass(frozen=True, slots=True)
class VersionChoice:
    """One archived label, and what its capture can actually serve.

    `--version` names an archived build, so the form offers the labels rather
    than a free text box. What each one *holds* goes
    with them, because "1.19 has no rules.json" is a real answer to "why did
    that run fail", and reading it off the form is cheaper than finding out from
    a run that took four minutes to say so.
    """

    label: str
    #: `bundle+pak`, or `-`. The inputs a capture kept.
    inputs: str
    #: Which of the four derived artefacts it holds, by name.
    holds: tuple[str, ...]
    #: True for the one a bare command would pick.
    newest: bool = False

    @property
    def summary(self) -> str:
        held = ", ".join(self.holds) or "no artefacts"
        return f"{self.inputs}; {held}"


def version_choices(archive: Archive) -> list[VersionChoice]:
    """Every archived label, newest build first, with what it can serve.

    Newest **first** and flagged, because Rule 4 makes the newest capture what a
    bare command means -- so the list and the default have to agree, or the form
    says one thing and the command it builds does another.
    """
    ordered = picker_versions(archive)
    out: list[VersionChoice] = []
    for index, entry in enumerate(ordered):
        version = archive.open(entry)
        out.append(
            VersionChoice(
                label=entry.label,
                inputs=version.inputs(),
                holds=tuple(a.value for a in Artefact if version.holds(a)),
                newest=index == 0,
            )
        )
    return out


# ----------------------------------------------------------------------
# review
# ----------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class ReviewRow:
    """One proposal, as the review page shows it.

    Everything a decision rests on travels with it. The score is a summary and
    the decision is made on what the routes actually saw, so `evidence` is not
    behind a click.
    """

    subject: str
    key: str
    name: str
    confidence: float
    band: str
    impact: int
    score: float
    source: str
    evidence: str
    contested: bool
    #: False where this subject has no hand-maintained file to write into. The
    #: page says so rather than showing a button that would do nothing.
    storable: bool


@dataclass(frozen=True, slots=True)
class SubjectTally:
    subject: str
    total: int
    confirmed: int
    proposed: int
    rejected: int
    unreachable: int


@dataclass(frozen=True, slots=True)
class ReviewContext:
    label: str
    versions: list[VersionEntry]
    tallies: list[SubjectTally]
    rows: list[ReviewRow]
    subjects: list[str]
    unbuilt: dict[str, str]

    @property
    def rows_json(self) -> list[dict[str, Any]]:
        """The queue as plain data, for the page's own script.

        The page filters and pages client-side for the same reason the rule and
        data browsers do: a served page can hand a browser its own data, and
        every keystroke going to the server would make searching two thousand
        rows feel like reading a database.
        """
        return [asdict(row) for row in self.rows]


#: Bands as a reader needs them, because 0.4 on its own says "less than 0.7"
#: and not "two routes reached this and read it differently". Taken from
#: `verdicts` rather than written again here: this page and `reports/naming.md`
#: describe the same four numbers, and a band worded two ways is one nobody can
#: quote back.
BANDS = BAND_MEANING

#: One built table per capture. Building it parses the whole bundle and walks
#: the corpus, which is most of a minute; a page that did that per click would
#: be unusable, and the archive's bundle for a label does not change.
_REVIEWED: dict[str, Any] = {}


def _sections_for(label: str) -> set[str]:
    """The section names extracted for this build, or none of them.

    An empty set is not a failure here: the ragged-index and unread-table
    subjects have nothing to say without extracted sections, and the other five
    still do. The page says how many subjects it is showing.
    """
    directory = paths.SECTIONS_ROOT / label
    return {path.stem for path in directory.glob("*.json")} if directory.is_dir() else set()


def review_table(archive: Archive, label: str | None) -> Any:
    """Every row of the verdict table for one capture, built once and kept.

    Raises:
        MissingArtefact: If the capture holds no rules, or has no archived
            bundle to read the game's own writes out of.
        KeyError: If ``label`` names a capture the archive does not hold.
    """
    from idleonwikibot.core.naming import collect

    version = archive.by_label(resolve_label(archive, label, Artefact.RULES))
    if version.label in _REVIEWED:
        return _REVIEWED[version.label]
    if not version.has_bundle or version.archive is None:
        raise MissingArtefact(
            f"{version.label} has no archived bundle, and the game's own writes "
            "are read out of it. Nothing can be judged without one."
        )
    records, _ = _load_records(version)
    source = version.archive.read_bundle(version.entry.sha256)
    table = collect.build(
        version.label, source, records, sections=_sections_for(version.label)
    )
    _REVIEWED[version.label] = table
    return table


def _review_row(row: Any) -> ReviewRow:
    from idleonwikibot.core.naming import store

    return ReviewRow(
        subject=row.subject,
        key=row.key,
        name=row.name or "",
        confidence=row.confidence,
        band=BANDS.get(row.confidence, f"{row.confidence:.1f}"),
        impact=row.impact,
        score=round(row.score, 1),
        source=row.source,
        evidence=row.evidence or row.note,
        contested=row.contested,
        storable=store.storable(row.subject) and bool(row.name),
    )


def review_context(archive: Archive, label: str | None) -> ReviewContext:
    """The review page: the split per subject, then the queue worst first."""
    table = review_table(archive, label)
    return ReviewContext(
        label=table.version,
        versions=picker_versions(archive),
        tallies=[
            SubjectTally(
                subject=one.subject,
                total=one.total,
                confirmed=one.confirmed,
                proposed=one.proposed,
                rejected=one.rejected,
                unreachable=one.unreachable,
            )
            for one in table.tallies()
        ],
        rows=[_review_row(row) for row in table.queue()],
        subjects=table.subjects,
        unbuilt=table.unbuilt,
    )


def record_decision(
    archive: Archive, label: str | None, subject: str, key: str, verdict: str
) -> str:
    """Confirm or reject **one** row, and say what was written where.

    The built table is patched rather than rebuilt: the only row that changed is
    the one just decided, and rebuilding parses the bundle again for a minute to
    learn what this function already knows.

    Raises:
        KeyError: If no proposal in this capture has that subject and key.
        NotStorable: If the subject keeps no hand-maintained file.
        ValueError: If the verdict is not one a person makes.
    """
    from idleonwikibot.core.naming import store
    from idleonwikibot.core.naming.verdicts import Verdict

    table = review_table(archive, label)
    for index, row in enumerate(table.rows):
        if row.subject != subject or row.key != key:
            continue
        if not row.name:
            raise ValueError(
                f"{key} carries evidence and no name, so there is nothing to "
                "confirm or reject. What it needs is somebody to work out what "
                "it holds."
            )
        path = store.decide(
            subject, key, verdict, row.name, source=row.source, evidence=row.evidence
        )
        table.rows[index] = replace(
            row,
            verdict=Verdict(verdict),
            confidence=1.0 if verdict == "confirmed" else 0.0,
        )
        return str(path)
    raise KeyError(f"No proposal in {table.version} for {subject} {key!r}.")
