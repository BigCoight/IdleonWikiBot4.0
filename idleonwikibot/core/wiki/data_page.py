"""The page type the bot publishes, and the notice every one carries.

A data page (``Module:X/data.json``) is the only kind of page the bot sends
every run; ``data_pages.only_data`` refuses any other.
"""

from __future__ import annotations

from dataclasses import dataclass

#: The content model a data page is created under.
JSON_MODEL = "json"


#: The warning every one of these pages carries. On the page, because a page
#: that says it elsewhere says it to nobody.
NOTICE = (
    "This page is written by IdleonWikiBot from the game's own files. "
    "**Do not edit it**: the next run replaces it and your change is lost. "
    "Anything wrong here is wrong in the bot, and is fixed there."
)


@dataclass(frozen=True, slots=True)
class DataPage:
    """One page this project owns, and where it goes."""

    #: The page's full title, namespace included.
    title: str
    text: str
    #: The content model to create it under; empty means the wiki decides.
    content_model: str = ""
    #: A filename safe on any platform, for writing it out beside the export.
    filename: str = ""

    def as_manifest(self) -> dict[str, str]:
        return {
            "title": self.title,
            "file": self.filename,
            "contentModel": self.content_model,
        }
