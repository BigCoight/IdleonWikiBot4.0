"""Which builds this checkout holds extracted, read when a fixture asks (importing the extractor takes seconds)."""

from __future__ import annotations

import json
from functools import cache
from pathlib import Path

from conftest import SECTIONS

from idleonwikibot.core.extract.runner import (
    MANIFEST,
)
from idleonwikibot.core.extract.sections import safe_filename
from idleonwikibot.core.store.archive import Archive


def newest_label() -> str | None:
    """The newest build extracted here, in the archive's order."""
    held = [one.label for one in Archive().in_build_order() if (SECTIONS / one.label / MANIFEST).is_file()]
    return held[-1] if held else None



__all__ = ["MANIFEST", "missing_sections", "newest_label"]


@cache
def missing_sections(directory: Path) -> tuple[str, ...]:
    """Sections the build's own manifest claims, and its directory lacks.

    **The manifest is the marker, and it is written last.** `extract` writes it
    after every pass has run (`extract.runner.extract_all`), so a directory
    holding one has been through the whole pipeline, and a directory without one
    was interrupted -- whatever else is in it. That is the difference an
    `is_dir()` test cannot see, and the reason a half-extracted build used to
    pass as present and then fail its tests as though the data were wrong.

    Only the sections the manifest recorded as `extracted` are looked for. The
    empty and failed ones have no file by design, and expecting them would
    report every complete build as half a build.

    Cached per directory: the manifest names 719 sections and every test that
    asks for a build asks through here.
    """
    manifest = directory / MANIFEST
    if not manifest.is_file():
        return ()
    payload = json.loads(manifest.read_text(encoding="utf-8"))
    return tuple(
        str(section["name"])
        for section in payload.get("sections", [])
        if section.get("status") == "extracted"
        and not (directory / f"{safe_filename(str(section['name']))}.json").is_file()
    )
