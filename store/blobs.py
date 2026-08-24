"""One copy of every distinct image the archive has ever seen.

The obvious scheme -- store the images that this capture changed -- does not
work, and looks as though it does, which is worse. Those bytes come out of the
*current* pak, so they are the picture *after* the patch; the picture before it
belongs to a pak Steam has already overwritten. A side-by-side built that way
would show the new art twice.

So every distinct image is stored once, under the content hash the asset manifest
already records for it. Any version's bytes are then reachable from the hash in
that version's own manifest, and before/after works from the second capture on.
Measured on 1.19: 16,232 distinct blobs, 38.6 MiB. Later captures write only what
they have not seen.

Files are laid out ``<aa>/<hash>.<ext>``, two hex characters deep. Flat would put
16,232 files in one directory for no gain.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path

#: How many leading hex characters of the hash name the shard directory.
SHARD = 2


class BlobMismatch(Exception):
    """Two different images claim the same content hash."""


@dataclass(frozen=True)
class BlobStore:
    """The content-addressed image store under ``archive/blobs/``."""

    root: Path

    def path(self, digest: str, suffix: str) -> Path:
        """Where one blob lives.

        Raises:
            ValueError: If the digest is not the hex the manifest records. A
                digest with a separator in it would escape the store.
        """
        if not digest or not all(c in "0123456789abcdef" for c in digest):
            raise ValueError(f"Not a content hash: {digest!r}")
        return self.root / digest[:SHARD] / f"{digest}{suffix}"

    def has(self, digest: str, suffix: str) -> bool:
        return self.path(digest, suffix).is_file()

    def read(self, digest: str, suffix: str) -> bytes:
        """One blob's bytes.

        Raises:
            FileNotFoundError: If it was never stored.
        """
        return self.path(digest, suffix).read_bytes()

    def add(self, digest: str, suffix: str, data: bytes) -> bool:
        """Store one image, if it is not stored already.

        The bytes of a blob that is already present are read back and compared
        rather than trusted. The manifest's hash is `sha256` truncated to 16 hex
        characters, and a store keyed on 64 bits that quietly served the wrong
        picture would be exactly the plausible-looking answer this project
        refuses to emit. Re-reading costs about 38 MB per capture, which is
        nothing beside the extraction that precedes it.

        Returns:
            True if this call wrote the blob, False if it was already there.

        Raises:
            BlobMismatch: If a blob is present under this digest with different
                bytes.
        """
        destination = self.path(digest, suffix)
        if destination.is_file():
            if destination.read_bytes() != data:
                raise BlobMismatch(
                    f"{destination} already holds different bytes under the same "
                    f"content hash {digest}. Either the truncated hash has "
                    f"collided or the store is corrupt; nothing was overwritten."
                )
            return False
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        return True

    def count(self) -> int:
        """How many blobs are stored. Walks the shards, so not free."""
        return sum(1 for _ in self.root.rglob("*.*")) if self.root.is_dir() else 0


def digest_of(data: bytes, length: int) -> str:
    """The content hash of some bytes, truncated the way the manifest truncates.

    Kept here rather than imported from the extractor so that a change to one is
    a visible change to the other: the archive's filenames and the manifest's
    ``hash`` field have to stay the same value or nothing in the store can be
    found from a manifest.
    """
    return hashlib.sha256(data).hexdigest()[:length]
