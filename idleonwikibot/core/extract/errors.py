"""Extraction failures.

Every failure here is structural: the bundle contained something the extractor
does not understand. These always raise, in both strict and lenient mode, because
they mean the extractor is broken rather than the game data being messy.
"""

from __future__ import annotations


class ExtractionError(Exception):
    """Base class for every extraction failure."""


class UnsupportedConstruct(ExtractionError):
    """The evaluator met a JavaScript construct it has no rule for.

    Carries enough context to find the offending code by eye: which section was
    being evaluated, the tree-sitter node type, the byte offset into the bundle,
    and a snippet of the source.
    """

    def __init__(
        self,
        node_type: str,
        snippet: str,
        offset: int,
        section: str | None = None,
    ) -> None:
        self.node_type = node_type
        self.snippet = snippet
        self.offset = offset
        self.section = section
        where = f"section {section!r}, " if section else ""
        super().__init__(
            f"Unsupported JavaScript construct <{node_type}> "
            f"({where}byte {offset}):\n    {snippet}"
        )


class UnknownIdentifier(ExtractionError):
    """A name was referenced that is neither a local nor a registered shim."""

    def __init__(self, name: str, section: str | None = None) -> None:
        self.name = name
        self.section = section
        where = f" in section {section!r}" if section else ""
        super().__init__(
            f"Unknown identifier {name!r}{where}. If this is a game-engine global, "
            f"add a shim for it in extract/shims.py."
        )


class SectionNotFound(ExtractionError):
    """A section a repository declared it needs is not in the extracted output."""

    def __init__(self, name: str, version: str) -> None:
        self.name = name
        self.version = version
        super().__init__(
            f"Section {name!r} was not found in version {version}. "
            f"It may have been renamed or removed in this patch."
        )


class StaleSection(ExtractionError):
    """A section is present, but an older extractor wrote it and left out a field.

    The section reads perfectly well and answers wrongly. ``_resources`` before a
    record stated its type is the case this exists for: the reader falls back to
    the typecode, the typecode is a position in that build's own type list, and
    the names that come out are the record ids read back as text -- ``'f'`` where
    the answer is ``Scenery2``. Nothing raises and no count moves.

    **A number cannot be compared here.** ``formatVersion`` is stamped at capture
    time and says nothing about which extractor wrote a section afterwards, so a
    capture stamped current can hold an older shape. The field the reader needs
    is the thing to ask for, and its absence is the whole answer: **the capture is
    not wrong, it is old**, and the command below is what brings it current.

    The tempting wrong answer is to read the old shape anyway. Two readers of one
    section means every later change to it has to keep both working, for captures
    that are re-derived on demand and cost one command each.
    """

    def __init__(self, name: str, version: str, missing: str, describes: str) -> None:
        self.name = name
        self.version = version
        self.missing = missing
        super().__init__(
            f"{version}'s {name} section was written before {missing}, so "
            f"{describes} cannot be read.\nIt is written by:\n    "
            f"python -m idleonwikibot extract --version {version} "
            f"--pak <that build's default.pak>"
        )


class FactNotFound(ValueError):
    """A fact is not where it has always been."""
