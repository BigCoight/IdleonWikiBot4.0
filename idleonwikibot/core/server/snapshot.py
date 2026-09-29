"""What the server said, kept as it said it, with the moment it said it.

One snapshot is one JSON file in ``archive-server/``, named by the UTC minute it
was taken -- ``2026-09-29T0320Z.json`` -- and holding, per document, either the
REST document **verbatim** or the refusal the server gave instead::

    {
      "taken": "2026-09-29T03:20:41Z",
      "bundle": "<sha256 of the N.js installed when it was taken>",
      "firebase": "<sha256[:12] of the firebase.js installed then>",
      "documents": {
        "_vars/_vars": {"status": 200, "document": {"name": ..., "fields": ...}},
        "_TOURNAMENT/_TOURNAMENT": {"status": 403, "error": {...}}
      }
    }

**The bundle's hash is what pairs a snapshot with a build.** The server's values
belong to whichever build the players were running when it was read, and a hash
is the identity a build has here. A snapshot names the ``firebase.js`` it was
taken beside, which is kept once per content in ``archive-server/firebase/``.

**Nothing here is a fixed table.** A snapshot is a reading; the newest one for a
build is the best available, and it says when it was taken.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from idleonwikibot.core.server.firestore import decode_document

#: Where copies of ``firebase.js`` are kept, one per content.
FIREBASE = "firebase"

#: How many hex digits of a ``firebase.js`` hash name its copy.
DIGEST_LENGTH = 12

#: How a snapshot file is named from the moment it was taken.
STAMP = "%Y-%m-%dT%H%MZ"


class NoSnapshot(Exception):
    """The server archive holds nothing that answers the question asked."""


@dataclass(frozen=True, slots=True)
class Reading:
    """One document as the server answered it."""

    status: int
    #: The REST document on 200, else None.
    document: dict[str, Any] | None
    #: Google's error object when the read was refused, else None.
    error: dict[str, Any] | None = None

    @property
    def fields(self) -> dict[str, Any] | None:
        """The document's fields decoded, as ``firebase.js`` receives them."""
        return None if self.document is None else decode_document(self.document)

    def to_json(self) -> dict[str, Any]:
        found: dict[str, Any] = {"status": self.status}
        if self.document is not None:
            found["document"] = self.document
        if self.error is not None:
            found["error"] = self.error
        return found

    @classmethod
    def from_json(cls, held: dict[str, Any]) -> Reading:
        return cls(int(held["status"]), held.get("document"), held.get("error"))


@dataclass(frozen=True, slots=True)
class Snapshot:
    """One run's readings."""

    taken: datetime
    #: sha256 of the ``N.js`` installed when this was taken.
    bundle: str
    #: The kept ``firebase.js`` this was taken beside, by its short hash.
    firebase: str
    documents: dict[str, Reading]

    @property
    def name(self) -> str:
        return self.taken.strftime(STAMP) + ".json"

    def decoded(self) -> dict[str, dict[str, Any]]:
        """Every document that was read, decoded; a refused one is absent."""
        found: dict[str, dict[str, Any]] = {}
        for path, reading in self.documents.items():
            fields = reading.fields
            if fields is not None:
                found[path] = fields
        return found

    def to_json(self) -> dict[str, Any]:
        return {
            "taken": self.taken.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "bundle": self.bundle,
            "firebase": self.firebase,
            "documents": {
                path: one.to_json() for path, one in sorted(self.documents.items())
            },
        }

    @classmethod
    def from_json(cls, held: dict[str, Any]) -> Snapshot:
        taken = datetime.strptime(held["taken"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        return cls(
            taken=taken,
            bundle=str(held["bundle"]),
            firebase=str(held["firebase"]),
            documents={
                path: Reading.from_json(one) for path, one in held["documents"].items()
            },
        )


def write(snapshot: Snapshot, root: Path) -> Path:
    """Keep a snapshot, refusing to overwrite one taken in the same minute.

    Raises:
        FileExistsError: If that minute already has a snapshot. Two runs a
            minute apart is not a rate a client makes, and the first reading
            is not replaced by the second.
    """
    root.mkdir(parents=True, exist_ok=True)
    path = root / snapshot.name
    if path.exists():
        raise FileExistsError(f"{path} already holds a snapshot taken that minute")
    path.write_text(
        json.dumps(snapshot.to_json(), indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return path


def load(path: Path) -> Snapshot:
    return Snapshot.from_json(json.loads(path.read_text(encoding="utf-8")))


def every(root: Path) -> list[Path]:
    """Every snapshot file, oldest first. The name sorts as the time does."""
    return sorted(root.glob("*Z.json")) if root.is_dir() else []


def newest(root: Path, bundle: str | None = None) -> Snapshot:
    """The most recent snapshot, or the most recent taken against one bundle.

    Raises:
        NoSnapshot: If there is none.
    """
    for path in reversed(every(root)):
        found = load(path)
        if bundle is None or found.bundle == bundle:
            return found
    against = f" taken against bundle {bundle[:12]}" if bundle else ""
    raise NoSnapshot(f"no snapshot{against} in {root}")


def keep_firebase(data: bytes, root: Path) -> str:
    """Keep one ``firebase.js`` by content, and return its short hash.

    A copy is written only when its content is new, so a snapshot a day costs
    nothing until the host app's code changes.
    """
    digest = hashlib.sha256(data).hexdigest()[:DIGEST_LENGTH]
    folder = root / FIREBASE
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{digest}.js"
    if not path.exists():
        path.write_bytes(data)
    return digest


def firebase_path(root: Path, digest: str) -> Path:
    """A kept ``firebase.js``.

    Raises:
        NoSnapshot: If that content was never kept.
    """
    path = root / FIREBASE / f"{digest}.js"
    if not path.is_file():
        raise NoSnapshot(f"no firebase.js {digest} in {root / FIREBASE}")
    return path
