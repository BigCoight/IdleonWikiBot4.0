"""The packaged-asset list: OpenFL's manifest, content-hashed against the pak.

Not a data function, so it is not one of the section pass's candidates -- but it
is a table the game ships, and treating it as a section means it appears in the
manifest and in the patch-day diff like everything else.

**Each image carries two hashes** (decision 91). ``hash`` is the hash of the bytes
as the pak stores them, which is the identity and is what every archived manifest
and every blob filename already keys on. ``imageHash`` is the hash of the picture
those bytes decompress to. Neither answers on its own the question a reader
actually has: the packed hash moves when the file is merely recompressed at a
different setting, and the image hash cannot tell a repack from an untouched
file. Together they say whether the *file* changed or the *picture* changed.

Measured on the one patch that can be checked either way, 1.19 to 1.20: 101
packed hashes moved and **all 101 were genuine redraws** -- no recompression
happened. So the distinction has cost nothing and caught nothing yet; it exists
because the day it does catch something, a report without it says the game
redrew art it did not touch.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.images import NotAnImage, unpack
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.extract.report import SectionResult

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
            **(_digests(asset, pak) if pak is not None else {}),
            **({"pathGroup": list(asset.path_group)} if asset.path_group else {}),
        }
        for asset in assets
    ]
    (destination / f"{ASSETS_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return [result]


def _digests(asset: Asset, pak: Pak) -> dict[str, str | None]:
    """The packed hash, and the picture's hash where there is a picture.

    Loose files -- the audio, which ships beside the blob rather than inside it
    -- have nothing to hash here, so they compare on size alone.

    ``imageHash`` is written only for assets that are actually stored compressed.
    Writing it equal to ``hash`` for the rest would look like a checked fact and
    be a restatement of the same one, which decision 22 is precisely about.
    """
    if asset.position is None:
        return {"hash": None}
    try:
        packed = pak.read(asset)
    except ExtractionError:
        return {"hash": None}
    digests: dict[str, str | None] = {"hash": _sha(packed)}
    try:
        picture = unpack(packed)
    except NotAnImage:
        # A stream that will not decompress is a fact about the pak worth
        # surviving: the packed hash still identifies the file, and the asset
        # diff falls back to it, so one bad member does not lose the other 17,439.
        return digests
    if picture is not packed:
        digests["imageHash"] = _sha(picture)
    return digests


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:DIGEST_LENGTH]
