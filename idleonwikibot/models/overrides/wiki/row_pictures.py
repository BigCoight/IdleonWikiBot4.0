"""The rows of ``overrides/wiki/row_pictures``, typed: how each repository's rows are pictured on the wiki."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class PictureRule(OverrideRow):
    """How one repository's rows are pictured; the file's header says what each field does."""

    asset: str = ""
    picture: str = ""
    item: str = ""
    renamed: str = ""
    none: str = ""
    owner: str = ""
    case: str = ""
    #: A field's value as the file name writes it, by field.
    words: dict[str, dict[str, str]] = {}
    #: Rows the game draws with a sprite no field of theirs names, by key.
    rows: dict[str, str] = {}


class ArtPart(OverrideRow):
    """New pictures of one kind, matched by their asset name."""

    #: A regular expression matched against the whole asset name (``NametagLeft_43``).
    pattern: str
    #: What the pictures are, as the plan states it.
    why: str


class NewArt(OverrideRow):
    """New pictures a row's rule cannot name: the kinds never sent, and names by hand."""

    part: list[ArtPart] = []
    #: Kinds named by hand: each new one needs its name in ``names``.
    hand: list[ArtPart] = []
    #: A picture's file name, by asset name (``ban_k``).
    names: dict[str, str] = {}


class RowPicturesFile(OverrideFile):
    """``overrides/wiki/row_pictures``: each repository's rule, by class name."""

    stem: ClassVar[str] = "row_pictures"

    repository: dict[str, PictureRule] = {}
    new_art: NewArt = NewArt()
