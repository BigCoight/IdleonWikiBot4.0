"""The host's bridge for a harness run: a kept ``firebase.js`` and a snapshot.

A rule that asks the host for a server value -- ``u.getServerVarLoad("A_MineCost")``
-- throws in a harness that has no host. With a :class:`Bridge`, the runner loads
the host's own ``firebase.js`` beside the game and answers its Firestore reads
from a snapshot, so the rule computes with the value the server held.

**Which ``firebase.js`` is the one the snapshot was taken beside**, kept in
``archive-server/firebase/``. The bridge changes far less often than the game;
the kept copy runs for any build, and needs no install.

**What the snapshot cannot answer is counted, not guessed.** A call that used a
bridge name outside :attr:`Bridge.answered` -- a per-player getter, an action,
a game-wide document the snapshot lacks -- counts as invented, and its answer is
not a check.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot.core.server.bridge import answered_by
from idleonwikibot.core.server.snapshot import Snapshot, firebase_path, newest


@dataclass(frozen=True, slots=True)
class Bridge:
    """What the runner needs to answer ``window.React.createElement``."""

    #: The host's ``firebase.js``.
    firebase: Path
    #: Decoded documents, keyed ``collection/document``.
    documents: dict[str, dict[str, Any]]
    #: When the snapshot was taken, for a caller to report beside its answers.
    taken: str

    @property
    def answered(self) -> set[str]:
        return answered_by(set(self.documents))

    def as_job(self) -> dict[str, Any]:
        return {
            "firebase": str(self.firebase),
            "documents": self.documents,
            "answered": sorted(self.answered),
        }


def from_snapshot(snapshot: Snapshot, root: Path) -> Bridge:
    """A bridge answering from one snapshot, with the ``firebase.js`` it was taken beside."""
    return Bridge(
        firebase=firebase_path(root, snapshot.firebase),
        documents=snapshot.decoded(),
        taken=snapshot.to_json()["taken"],
    )


def newest_bridge(root: Path, bundle: str | None = None) -> Bridge:
    """The bridge from the newest snapshot, or the newest taken against one bundle.

    Raises:
        NoSnapshot: If the server archive holds none.
    """
    return from_snapshot(newest(root, bundle), root)
