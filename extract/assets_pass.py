"""The packaged-asset list: OpenFL's manifest, content-hashed against the pak.

Not a data function, so it is not one of the section pass's candidates -- but it
is a table the game ships, and treating it as a section means it appears in the
manifest and in the patch-day diff like everything else.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from extract.errors import ExtractionError
from extract.manifest import Asset, read_manifest
from extract.pak import Pak
from extract.report import SectionResult

#: The asset manifest is written as a section so that repositories can read it the
#: same way they read everything else. The leading underscore keeps it out of the
#: namespace the game's own section names occupy.
ASSETS_SECTION = "_assets"

#: Enough hash to tell two versions of one file apart, and short enough that
#: 17,936 of them do not dominate the file they are written to.
DIGEST_LENGTH = 16


def asset_pass(
    source: bytes, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """Write the packaged-asset list alongside the data sections."""
    result = SectionResult(
        name=ASSETS_SECTION,
        owner="ManifestResources",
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

    # A blob that does not match this manifest would hash the wrong bytes for
    # every asset, and the hashes would look perfectly plausible.
    if pak is not None and not pak.matches(assets):
        pak = None
        result.error = (
            "The packed asset blob does not match this bundle's manifest, so "
            "content hashes and resource names were skipped."
        )

    payload = [
        {
            "id": asset.id,
            "kind": asset.kind,
            "bytes": asset.bytes,
            "preload": asset.preload,
            # A content hash is what makes "this image changed" answerable at all:
            # a size can stay identical across a redraw, and usually does for the
            # small UI icons. Truncated because it only ever gets compared with
            # another one of these, never used as a security claim.
            **({"hash": _digest(asset, pak)} if pak is not None else {}),
            **({"pathGroup": list(asset.path_group)} if asset.path_group else {}),
        }
        for asset in assets
    ]
    (destination / f"{ASSETS_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return [result]


def _digest(asset: Asset, pak: Pak) -> str | None:
    """A content hash for one asset, or ``None`` if it is not in the blob.

    Loose files -- the audio, which ships beside the blob rather than inside it
    -- have nothing to hash here, so they compare on size alone.
    """
    if asset.position is None:
        return None
    try:
        return hashlib.sha256(pak.read(asset)).hexdigest()[:DIGEST_LENGTH]
    except ExtractionError:
        return None
