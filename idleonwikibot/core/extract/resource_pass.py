"""Stencyl's resource table: the real names behind the numbered assets.

Not a data function either, so it does not appear among the section pass's
candidates -- but decoding it needs the same asset manifest and packed blob
that :mod:`extract.assets_pass` reads. This pass re-reads the manifest itself
rather than being handed the other pass's parsed result. The alternative is one
bolted-together function returning a two-element list with an asset result and a
resource result tucked inside it.
Reading the manifest twice costs a few thousand cheap dict lookups against an
extraction that also parses a 36 MB bundle, so nothing measurable is lost, and
each pass can now report its own failure instead of one hiding behind the other.
"""

from __future__ import annotations

import json
import struct
from pathlib import Path

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.pak import RESOURCES, Pak, resource_table
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.resources import read_resources

#: Stencyl's own table of what the numbered assets are called.
RESOURCES_SECTION = "_resources"


def resource_pass(
    source: bytes, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """Write Stencyl's resource table, which names the numbered assets.

    Recorded as a failed section rather than raised when the manifest cannot be
    read, the blob is missing, or the blob does not match the manifest: a bundle
    handed over on its own has no ``default.pak`` beside it, and any of these
    should cost the numbered names rather than the whole extraction.
    """
    result = SectionResult(
        name=RESOURCES_SECTION,
        owner="StencylResources",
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
            f"No packed asset blob matching this bundle, so {RESOURCES} could "
            "not be read."
        )
        return [result]
    try:
        resources = read_resources(resource_table(assets, pak))
    except (ExtractionError, ValueError, KeyError, struct.error) as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return [result]

    payload = [
        {
            "id": resource.id,
            "kind": int(resource.kind),
            "name": resource.name,
            **({"spriteId": resource.sprite_id} if resource.sprite_id is not None else {}),
            # Written only where there are any, so 676 of 691 rows are unchanged
            # and a diff of this section still reads as a list of names.
            **(
                {
                    "animations": [
                        {"name": animation.name, "durations": list(animation.durations)}
                        for animation in resource.animations
                    ],
                    # How many of them can be matched to a file by position.
                    # Written beside the list rather than inferred from it:
                    # the list carries no mark of where the scan lost count,
                    # and a sheet named past that point is named off a list
                    # that has slipped.
                    "aligned": resource.aligned,
                }
                if resource.animations
                else {}
            ),
        }
        for resource in resources
    ]
    (destination / f"{RESOURCES_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return [result]
