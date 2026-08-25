"""What the pak's stored bytes actually are.

``default.pak`` keeps its contents compressed and :meth:`extract.pak.Pak.read`
returns what is stored, so the bytes of an asset are not the picture. The module
knew this for two files -- ``pak.py``'s docstrings say ``resources.mbs`` and
``scenes.mbs`` come back "still gzipped" -- and the knowledge was never applied to
images. The result was a 38.6 MB store of gzip streams saved under ``.png`` names,
none of which any viewer would open, when side-by-side art was the entire
justification for keeping them. Measured: **all 16,232 blobs** begin ``1f 8b 08``.

It lives here rather than in :mod:`store.blobs` because it is a fact about the
pak's format, not about the archive. The archive, the image export and the asset
extractor all need it, and the stage boundaries say a fact about the game's files
belongs with the code that reads them.
"""

from __future__ import annotations

import gzip
import struct

#: A gzip member's first two bytes. Checked rather than assumed: the pak is free
#: to store a file uncompressed, so a blind ``gzip.decompress`` would fail on a
#: file that needed nothing doing to it.
GZIP_MAGIC = b"\x1f\x8b"

#: A PNG's eight-byte signature.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


class NotAnImage(Exception):
    """Bytes that do not decode as the picture they claim to be."""


def unpack(data: bytes) -> bytes:
    """The picture inside some packed asset bytes.

    Anything that is not a gzip member is returned unchanged rather than assumed
    to be one. The pak's format allows either and the magic is one comparison.

    Raises:
        NotAnImage: If a gzip member is truncated or corrupt. Returning the
            compressed bytes on failure would put the original bug back, quietly
            -- which is the whole shape of the defect this module exists to fix.
    """
    if not data.startswith(GZIP_MAGIC):
        return data
    try:
        return gzip.decompress(data)
    except (OSError, EOFError) as error:
        raise NotAnImage(f"gzip stream would not decompress: {error}") from error


def png_dimensions(data: bytes) -> tuple[int, int]:
    """A PNG's width and height, read out of its IHDR.

    Decoding is the only check worth making on a written image. Testing the first
    eight bytes proves the signature is there, not that anything can read what
    follows -- and the bug this replaces produced files whose *first* bytes were
    exactly the tell.

    Raises:
        NotAnImage: If the signature or the IHDR is not where it has to be.
    """
    if not data.startswith(PNG_MAGIC):
        raise NotAnImage(f"not a PNG: starts {data[:8].hex() or '<empty>'}")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise NotAnImage("PNG has no IHDR chunk where one has to be")
    width, height = struct.unpack(">II", data[16:24])
    return int(width), int(height)
