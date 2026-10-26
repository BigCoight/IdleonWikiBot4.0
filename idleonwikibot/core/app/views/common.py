"""What every view of the app shares: the builds a picker offers, which one a label names, and the sections and records a build holds."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from urllib.parse import quote

from idleonwikibot.core.app.crossref import repositories_by_section
from idleonwikibot.core.diff.assets import AssetChange
from idleonwikibot.core.logic.highlight import Destination
from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.entry import Artefact, VersionEntry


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
