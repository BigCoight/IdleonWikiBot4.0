"""Stencyl's scene table: the real names behind the numbered maps.

Not a data function either, so it does not appear among the section pass's
candidates -- but decoding it needs the same asset manifest and packed blob
that :mod:`extract.assets_pass` reads. It re-reads the manifest itself rather
than being handed the other pass's parsed result: a few thousand cheap dict
lookups against an extraction that also parses a 36 MB bundle costs nothing
measurable, and each pass can report its own failure instead of one hiding
behind the other.
"""

from __future__ import annotations

import json
import struct
from pathlib import Path

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.pak import SCENES, Pak, scene_table
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.scenes import read_scenes

#: Stencyl's own table of what the numbered maps are called.
SCENES_SECTION = "_scenes"


def scene_pass(
    source: bytes, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """Write Stencyl's scene table, which names the numbered maps.

    Failed rather than raised for the same reasons as the resource table: a
    bundle handed over without its ``default.pak``, or an unreadable manifest,
    should cost the map names and not the whole extraction.
    """
    result = SectionResult(
        name=SCENES_SECTION,
        owner="StencylScenes",
        module=None,
        offset=0,
        status="extracted",
    )
    try:
        assets = read_manifest(source)
    except (ExtractionError, ValueError, KeyError) as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return [result]

    if pak is None or not pak.matches(assets):
        result.status = "failed"
        result.error = (
            f"No packed asset blob matching this bundle, so {SCENES} could not "
            "be read."
        )
        return [result]
    try:
        scenes = read_scenes(scene_table(assets, pak))
    except (ExtractionError, ValueError, KeyError, struct.error) as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return [result]

    payload = [{"id": scene.id, "name": scene.name} for scene in scenes]
    (destination / f"{SCENES_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return [result]
