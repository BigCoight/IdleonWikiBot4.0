"""One copy of every distinct image the archive has ever seen.

Two stores live here, and the difference between them is the whole of decisions
86, 92 and 98.

:class:`BlobStore` is the original: content-addressed, sharded, holding whatever
bytes it was given. It backs ``archive/blobs/``, which is now **frozen**. Nothing
writes to it again and nothing is removed from it, because it is still the only
surviving copy of some pictures -- measured, **76 blobs totalling 2,531,807
bytes** belong to 1.19 and to nothing else, and 1.19's pak was overwritten by
Steam before its inputs were ever archived. Decision 86 demoted the store to a
cache on the grounds that the paks make it recoverable; for every capture from
1.21 that is true, and for 1.19 it is not.

:class:`ImageCache` is what replaces it: the same layout under ``cache/``, but
holding **decompressed** bytes, so a file called ``.png`` is a PNG. It is a cache
and may be deleted at any time -- rebuilt from an archived pak where there is one,
and seeded from the frozen store where there is not.

The reason the two cannot be one store is that ``default.pak`` keeps its contents
compressed and :meth:`extract.pak.Pak.read` returns what is stored. So the hash
the manifest records -- and therefore the name a blob is filed under -- is the
hash of the *packed* bytes, while the bytes worth keeping are the picture. The
cache is keyed on the packed hash and stores the picture, which is the only
arrangement in which a manifest can find its own images and a person can open one.

Files are laid out ``<aa>/<hash>.<ext>``, two hex characters deep. Flat would put
16,232 files in one directory for no gain.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.images import NotAnImage, unpack

#: How many leading hex characters of the hash name the shard directory.
SHARD = 2

#: Derived data that may be deleted at any time. Deliberately outside
#: ``archive/``: putting regenerable bytes into the one directory with no second
#: copy is exactly what decision 50 avoided.
CACHE_ROOT = paths.CACHE_ROOT

#: The unpacked image cache, under :data:`CACHE_ROOT`.
IMAGES = "blobs"


class BlobMismatch(Exception):
    """Two different images claim the same content hash."""


#: Re-exported so that a reader of this module can see what "unpacked" means
#: without following an import. The implementation lives in :mod:`extract.images`
#: because it is a fact about the pak's format, not about the archive.
__all__ = [
    "BlobMismatch",
    "BlobStore",
    "CACHE_ROOT",
    "ImageCache",
    "NotAnImage",
    "digest_of",
    "unpack",
]


@dataclass(frozen=True)
class BlobStore:
    """A content-addressed store of asset bytes, as archived."""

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


@dataclass(frozen=True)
class ImageCache:
    """Decompressed pictures, keyed by the hash of their packed bytes.

    Keyed on the *packed* hash rather than on the picture's own, because that is
    what ``_assets.json`` records for every asset and therefore the only key a
    manifest can look an image up by. Decision 91 puts the image hash in the
    manifest as well, beside it -- but as a fact about the asset, not as the key
    to this store, so no archived manifest has to change.
    """

    root: Path = field(default_factory=lambda: CACHE_ROOT / IMAGES)

    @property
    def blobs(self) -> BlobStore:
        return BlobStore(self.root)

    def has(self, digest: str, suffix: str) -> bool:
        return self.blobs.has(digest, suffix)

    def read(self, digest: str, suffix: str) -> bytes:
        """One cached picture.

        Raises:
            FileNotFoundError: If it is not cached.
        """
        return self.blobs.read(digest, suffix)

    def store(self, digest: str, suffix: str, packed: bytes) -> bool:
        """Unpack one asset into the cache, checking it is the asset it claims.

        The packed bytes are hashed *before* being decompressed, because the
        digest names the packed form. A caller that had the wrong pak open would
        otherwise fill the cache with plausible-looking pictures under someone
        else's hashes, which is precisely the failure decision 30 was written to
        avoid.

        Returns:
            True if this call wrote the file, False if it was already cached.

        Raises:
            BlobMismatch: If the bytes do not hash to the digest given.
            NotAnImage: If a gzip member will not decompress.
        """
        actual = digest_of(packed, len(digest))
        if actual != digest:
            raise BlobMismatch(
                f"These bytes hash to {actual}, not {digest}. They belong to a "
                f"different build; nothing was cached."
            )
        if self.blobs.has(digest, suffix):
            return False
        self.blobs.add(digest, suffix, unpack(packed))
        return True

    def count(self) -> int:
        return self.blobs.count()


def digest_of(data: bytes, length: int) -> str:
    """The content hash of some bytes, truncated the way the manifest truncates.

    Kept here rather than imported from the extractor so that a change to one is
    a visible change to the other: the archive's filenames and the manifest's
    ``hash`` field have to stay the same value or nothing in the store can be
    found from a manifest.
    """
    return hashlib.sha256(data).hexdigest()[:length]
