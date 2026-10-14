"""The one run that reaches the game's server: read the game-wide documents, once.

**What is read is :data:`DOCUMENTS` and nothing else** -- two Firestore
documents that every player's client reads, keyed by no player. A run is one
sign-in and one ``GET`` per document, which is fewer requests than one client
makes on starting.

**Refused is recorded, not retried.** A document the security rules keep from
this account comes back as a 403 with Google's reason, and the snapshot holds
that reason where the document would be. Asking again changes nothing.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from idleonwikibot.core.extract.source import AsarArchive, find_game, load_bundle
from idleonwikibot.core.server import firestore, snapshot
from idleonwikibot.core.server.auth import Credentials, id_token
from idleonwikibot.core.server.bridge import HANDLERS, TOURNAMENT, VARS, handler_names
from idleonwikibot.core.server.firestore import Opener, urlopen

#: Every document a run reads. Both are read by every client at sign-in, and
#: neither holds anything about one player.
DOCUMENTS = (VARS, TOURNAMENT)

#: Where the host's bridge lives inside ``app.asar``.
FIREBASE_PATH = ("distBuild", "static", "game", "lib", "firebase.js")


@dataclass(frozen=True, slots=True)
class Installed:
    """What the game install holds that a snapshot is paired with."""

    #: sha256 of ``N.js``.
    bundle: str
    #: The host's ``firebase.js``, as bytes.
    firebase: bytes


def installed(game_dir: Path | None = None) -> Installed:
    """The installed bundle's hash and ``firebase.js``, read out of ``app.asar``.

    Raises:
        GameNotFound: If there is no install.
    """
    bundle = load_bundle(game_dir=game_dir)
    asar = game_dir / "resources" / "app.asar" if game_dir else find_game().asar
    return Installed(
        bundle=bundle.sha256, firebase=AsarArchive(asar).read(*FIREBASE_PATH)
    )


@dataclass(frozen=True, slots=True)
class Taken:
    """What a run wrote, and what it noticed about the host's code."""

    path: Path
    snapshot: snapshot.Snapshot
    #: Handlers the installed ``firebase.js`` defines that the bridge map does
    #: not classify, and the reverse. Either means the map is out of date.
    unmapped: tuple[str, ...]
    gone: tuple[str, ...]


def run(
    installed: Installed,
    root: Path,
    credentials: Credentials | None,
    opener: Opener = urlopen,
    now: Callable[[], datetime] = lambda: datetime.now(UTC),
) -> Taken:
    """Sign in, read every document, keep the snapshot.

    Args:
        installed: The bundle's hash and the ``firebase.js`` beside it.
        root: The server archive.
        credentials: The bot account's refresh token or email and password, or None to read
            as nobody -- which the security rules answer for ``_vars`` and
            refuse for ``_TOURNAMENT``.
        opener: The network.
        now: The clock, so a test can name the file.

    Raises:
        SignInRefused: If the account could not sign in. Nothing is read
            and nothing is written.
        FileExistsError: If a snapshot was already taken this minute.
    """
    opener = firestore.read_only(opener)
    token = id_token(credentials, opener) if credentials else None
    readings: dict[str, snapshot.Reading] = {}
    for path in DOCUMENTS:
        status, body = firestore.get(path, token, opener)
        if status == 200:
            readings[path] = snapshot.Reading(status, body)
        else:
            error = body.get("error") if isinstance(body, dict) else None
            readings[path] = snapshot.Reading(
                status, None, error if isinstance(error, dict) else {"body": body}
            )
    digest = snapshot.keep_firebase(installed.firebase, root)
    taken = snapshot.Snapshot(
        taken=now().replace(microsecond=0),
        bundle=installed.bundle,
        firebase=digest,
        documents=readings,
    )
    written = snapshot.write(taken, root)
    defined = handler_names(installed.firebase.decode("utf-8", "replace"))
    return Taken(
        path=written,
        snapshot=taken,
        unmapped=tuple(sorted(set(defined) - set(HANDLERS))),
        gone=tuple(sorted(set(HANDLERS) - set(defined))),
    )
