"""The pages that make the wiki read the bot's data, and whose they are.

A subject moves onto Cargo through two kinds of page. The bot writes
``Module:X/data.json`` and rewrites it every run; the module, the store template
and the display templates around it are written **once** and from then on belong
to whoever maintains the wiki. Those live in ``wiki/`` in this repository so a
page lost on the wiki can be restored and a change to one is reviewable beside
the code producing the data it reads.

This module reads that folder so the once can be done by the bot instead of by
hand. It settles two things the folder cannot say for itself.

**A filename is not a title, and the mapping does not invert.** A wiki title
holds characters Windows refuses, so ``:`` and ``/`` become ``_`` -- and a space
is already ``_`` in a wiki title. Three different characters arrive as the same
one: ``Template_TomeStore.wiki`` is ``Template:TomeStore``,
``Template_TomeTable_row.wiki`` is ``Template:TomeTable/row``, and
``Data_Talent_Notes.wiki`` is ``Data:Talent Notes``. No rule recovers that, so
the titles are declared in :data:`MANIFEST` and a test holds the two in step.

**Nothing here may name an article.** Every page in the folder is a template, a
module or a data page, and this refuses any other namespace outright. It is the
bound on ``--overwrite``: a handed-over page carries no marker, so the marker
guard cannot be what protects an article from being rewritten by this path, and
this check is what does instead.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot import paths

#: The folder holding one file per page, beside the code producing its data.
FOLDER = paths.REPO_ROOT / "wiki"

#: What names each file's page. A filename cannot carry a wiki title, and the
#: replacement is not reversible, so the answer is written down rather than
#: derived.
MANIFEST = "_pages.json"

#: The ledger of the pages the bot created (`core/wiki/ledger.py`).
LEDGER = "_bot_pages.json"

#: The files in the folder that are not pages: the prose that explains it to a
#: person, the manifest, and the ledger.
NOT_A_PAGE = frozenset({"README.md", MANIFEST, LEDGER})

#: The only namespaces a page here may be in. **The article namespace is
#: deliberately absent**: these pages are created without a marker, so nothing
#: on the page itself would stop a later ``--overwrite`` rewriting it, and an
#: article is exactly what must never be rewritten that way.
#: ``Help:`` holds the reference pages editors read, written once and kept by
#: editors after.
NAMESPACES = ("Template:", "Module:", "Data:", "Help:")


class NotHandedOver(ValueError):
    """A file in the folder cannot be published as it stands."""


@dataclass(frozen=True, slots=True)
class HandedOverPage:
    """One page written once, then somebody else's."""

    title: str
    text: str
    #: The file it came from, for saying which one a complaint is about.
    filename: str

    @property
    def content_model(self) -> str:
        """What the wiki should create it under.

        Empty for wikitext, which is right for a template and a data page. A
        Lua module is ``Scribunto``, and the wiki validates against it -- a
        module with a syntax error is refused rather than published broken. A
        stylesheet is ``sanitized-css``, the model TemplateStyles loads.
        """
        if self.filename.endswith(".lua"):
            return "Scribunto"
        return "sanitized-css" if self.filename.endswith(".css") else ""


def read(folder: Path = FOLDER) -> list[HandedOverPage]:
    """Every page the folder holds, in title order.

    Raises:
        NotHandedOver: If a file has no entry in the manifest, if an
            entry names a file that is not there, or if a title is in a
            namespace this may not write. **Refused rather than skipped**: a
            file nobody has given a title to is a page somebody meant to
            publish, and quietly leaving it out is how it stays unpublished.
    """
    declared = json.loads((folder / MANIFEST).read_text(encoding="utf-8"))
    titles = {str(one["file"]): str(one["title"]) for one in declared}
    present = {
        path.name for path in folder.iterdir() if path.name not in NOT_A_PAGE
    }

    if unnamed := sorted(present - set(titles)):
        raise NotHandedOver(
            f"{FOLDER.name}/{MANIFEST} gives no title for: {', '.join(unnamed)}. "
            f"A filename cannot be turned back into a title, so every file needs "
            f"an entry."
        )
    if missing := sorted(set(titles) - present):
        raise NotHandedOver(
            f"{FOLDER.name}/{MANIFEST} names files that are not there: "
            f"{', '.join(missing)}."
        )

    pages: list[HandedOverPage] = []
    for filename, title in titles.items():
        if not title.startswith(NAMESPACES):
            raise NotHandedOver(
                f"{title!r} (from {filename}) is not in {', '.join(NAMESPACES)}. "
                f"These pages are created without a marker, so nothing on the "
                f"page would stop a later --overwrite; an article must never be "
                f"written from here."
            )
        pages.append(
            HandedOverPage(
                title=title,
                text=(folder / filename).read_text(encoding="utf-8"),
                filename=filename,
            )
        )
    return sorted(pages, key=lambda one: one.title)


def for_subject(subject: str, folder: Path = FOLDER) -> list[HandedOverPage]:
    """The pages whose title mentions ``subject``, for setting one up at a time.

    Matched on the title rather than the filename because the title is what a
    person asking for `Tome` has in mind, and case-insensitively because
    `Gemshop` and `GemShop` are both on the wiki already.
    """
    wanted = subject.lower()
    return [one for one in read(folder) if wanted in one.title.lower()]
