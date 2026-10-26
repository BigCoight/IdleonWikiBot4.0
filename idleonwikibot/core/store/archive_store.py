"""The archive's content-addressed store of bundles and paks: where each is, reading one, and storing one once."""

from __future__ import annotations

import gzip
from collections.abc import Callable
from pathlib import Path

from idleonwikibot.core.store.archived_version import MissingArtefact


class _Store:
    """The archive's bundles and paks, by hash."""

    root: Path

    def bundle_path(self, sha256: str) -> Path:
        return self.root / BUNDLES / f"{sha256[:12]}{BUNDLE_SUFFIX}"

    def pak_path(self, sha256: str) -> Path:
        return self.root / PAKS / f"{sha256[:12]}{PAK_SUFFIX}"

    def has_bundle(self, sha256: str) -> bool:
        return self.bundle_path(sha256).is_file()

    def has_pak(self, sha256: str) -> bool:
        return self.pak_path(sha256).is_file()

    def read_bundle(self, sha256: str) -> bytes:
        """The archived ``N.js``, decompressed.

        Raises:
            MissingArtefact: If this build's bundle was never archived. Nothing
                can produce it -- Steam overwrites the file in place -- so the
                message says that rather than naming a command.
        """
        path = self.bundle_path(sha256)
        if not path.is_file():
            raise MissingArtefact(
                f"No bundle archived for {sha256[:12]}, so nothing can be "
                f"re-derived from it. Steam overwrites N.js in place, so a build "
                f"whose bundle was not archived on the day cannot be fetched again."
            )
        return gzip.decompress(path.read_bytes())

    def store_bundle(self, sha256: str, data: bytes) -> bool:
        """Archive one ``N.js``, gzipped.

        Returns:
            True if this call wrote it, False if it was already archived. An
            archived input is never overwritten: it is the one thing here that
            cannot be made again, and a re-capture has no business touching it.
        """
        return _write_once(self.bundle_path(sha256), lambda: gzip.compress(data))

    def store_pak(self, sha256: str, data: bytes) -> bool:
        """Archive one ``default.pak``, raw -- it returns 1.03:1 from gzip.

        Returns:
            True if this call wrote it, False if it was already archived.
        """
        return _write_once(self.pak_path(sha256), lambda: data)


#: The game's own inputs, named by short hash rather than by label -- a label
#: is an annotation somebody applies, and can be changed or lost.
BUNDLES = "bundles"


PAKS = "paks"


#: Suffixes for the two inputs. The bundle is gzipped because it goes 5.5:1; the
#: pak is not, because it returns 1.03:1 and is already 41 MB.
BUNDLE_SUFFIX = ".js.gz"


PAK_SUFFIX = ".pak"


def _write_once(path: Path, produce: Callable[[], bytes]) -> bool:
    """Write a file only if it is not there, and say whether it wrote.

    ``produce`` is a callable rather than the bytes themselves so that gzipping
    23.5 MB is not paid for on a re-capture that is about to skip the write.
    """
    if path.is_file():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(produce())
    return True
