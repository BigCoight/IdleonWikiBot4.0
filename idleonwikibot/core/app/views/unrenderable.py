"""An asset the app cannot draw, said in words: its size and the section it decodes into."""

from __future__ import annotations

import re
from pathlib import Path

from idleonwikibot.core.app.views.common import AssetPreview
from idleonwikibot.core.diff.assets import AssetChange
from idleonwikibot.core.diff.sections import SectionDiff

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
