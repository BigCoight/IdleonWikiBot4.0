"""A capture's artefacts as the extraction writes them, for tests that name only what they are about."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord

#: What a section's outcome holds besides what a test names.
SECTION: dict[str, Json] = {"owner": "", "module": None, "offset": 0, "status": "extracted", "entries": 0, "error": None}


def full_manifest(partial: Mapping[str, Json]) -> dict[str, Json]:
    """``partial`` as a whole manifest: every key the extraction writes, the counts from its sections.

    A ``version`` key, which no extraction writes, names the directory the build was extracted into.
    """
    given = dict(partial)
    label = given.pop("version", "test")
    held = given.get("sections", [])
    filled = [{**SECTION, **one} for one in held if isinstance(one, dict)] if isinstance(held, list) else []
    failed = sum(1 for one in filled if one["status"] == "failed")
    sections: list[Json] = []
    sections.extend(filled)
    whole: dict[str, Json] = {
        "extracted_as": label, "total_definitions": len(sections), "candidates": len(sections),
        "extracted": len(sections) - failed, "empty": 0, "failed": failed, "sha256": None, "build_id": None,
    }
    return {**whole, **given, "sections": list(sections)}


def full_asset(row: Mapping[str, Json]) -> dict[str, Json]:
    """``row`` as an asset row the extraction lists: an image, empty, not preloaded, where the test says no more."""
    return {"kind": "IMAGE", "bytes": 0, "preload": False, **row}


def asset_record(row: Mapping[str, Json]) -> AssetRecord:
    """:func:`full_asset`, read as the model."""
    return AssetRecord.from_entry(full_asset(row))
