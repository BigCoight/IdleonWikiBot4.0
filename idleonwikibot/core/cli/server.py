"""``server`` -- read the game-wide values the client fetches, and describe them.

    python -m idleonwikibot server fetch              # sign in, read, keep a snapshot
    python -m idleonwikibot server fetch --anonymous  # no account: `_vars` only
    python -m idleonwikibot server record             # sign in, add today's shop to the history
    python -m idleonwikibot server show               # the newest snapshot

``fetch`` is the one command in this project that reads the game's server. It
signs the bot's own account in from ``idleon-server-credentials.toml`` beside
the checkout, reads the documents :data:`~idleonwikibot.core.server.fetch.DOCUMENTS`
names, and writes one dated snapshot to ``archive-server/``. **Nothing the
credentials file holds is printed**, and a refusal is reported by Google's
reason alone.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.credentials_file import CredentialsProblem
from idleonwikibot.core.extract.source import GameNotFound
from idleonwikibot.core.server import auth, fetch, record
from idleonwikibot.core.server.bridge import TOURNAMENT, VARS
from idleonwikibot.core.server.snapshot import NoSnapshot, Snapshot, load, newest
from idleonwikibot.paths import SERVER_ARCHIVE_ROOT


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    server = subcommands.add_parser(
        "server",
        help="Read the game-wide values the client fetches from the game's "
        "server, and describe the snapshots kept.",
    )
    actions = server.add_subparsers(dest="action", required=True)

    fetching = actions.add_parser(
        "fetch",
        help="Sign in as the bot account, read the game-wide documents, and "
        "keep one dated snapshot in archive-server/.",
    )
    fetching.add_argument(
        "--credentials",
        type=Path,
        help=f"The server credentials file. Default: ${auth.CREDENTIALS_VAR}, "
        f"else {auth.CREDENTIALS} beside the checkout.",
    )
    fetching.add_argument(
        "--anonymous",
        action="store_true",
        help="Read without signing in. The server answers `_vars` and refuses "
        "`_TOURNAMENT`; the refusal is kept in the snapshot as the server gave it.",
    )
    fetching.add_argument("--game-dir", type=Path, help="The game's install directory.")
    _add_root(fetching)
    fetching.set_defaults(handler=run_fetch)

    recording = actions.add_parser(
        "record",
        help="Sign in as the bot account and add the tournament shop's shop day to "
        "archive-server/tournament-history.jsonl, unless that day is there.",
    )
    recording.add_argument(
        "--credentials",
        type=Path,
        help=f"The server credentials file. Default: ${auth.CREDENTIALS_VAR}, "
        f"else {auth.CREDENTIALS} beside the checkout.",
    )
    _add_root(recording)
    recording.set_defaults(handler=run_record)

    showing = actions.add_parser("show", help="Describe the newest snapshot.")
    showing.add_argument(
        "--snapshot", type=Path, help="A snapshot file instead of the newest."
    )
    _add_root(showing)
    showing.set_defaults(handler=run_show)


def _add_root(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--server-archive",
        type=Path,
        default=SERVER_ARCHIVE_ROOT,
        help="Where snapshots are kept.",
    )


def run_fetch(args: argparse.Namespace) -> int:
    credentials: auth.Credentials | None = None
    if not args.anonymous:
        path = args.credentials or auth.credentials_file()
        try:
            credentials = auth.read_credentials(path)
        except CredentialsProblem as problem:
            return fail(
                f"{problem}\nWrite `refresh_token`, or `email` and `password`, for the bot's account "
                f"there, or run with --anonymous to read `_vars` only."
            )
    try:
        installed = fetch.installed(args.game_dir)
        taken = fetch.run(installed, args.server_archive, credentials)
    except (GameNotFound, auth.SignInRefused, FileExistsError) as error:
        return fail(error)
    print(f"wrote        : {taken.path}")
    describe(taken.snapshot)
    if taken.unmapped or taken.gone:
        print()
        print("The installed firebase.js does not match the bridge map:")
        for name in taken.unmapped:
            print(f"    new handler, not classified : {name}")
        for name in taken.gone:
            print(f"    classified, no longer defined: {name}")
    return 0


def run_record(args: argparse.Namespace) -> int:
    path = args.credentials or auth.credentials_file()
    try:
        credentials = auth.read_credentials(path)
        taken = record.run(credentials, args.server_archive / record.HISTORY)
    except CredentialsProblem as problem:
        return fail(problem)
    except (auth.SignInRefused, record.RecordRefused) as error:
        return fail(error)
    print(f"shop day {taken.day}: {'added' if taken.added else 'already recorded'}")
    print(f"leaderboards changed: {', '.join(taken.boards) or 'none'}")
    return 0


def run_show(args: argparse.Namespace) -> int:
    try:
        found = load(args.snapshot) if args.snapshot else newest(args.server_archive)
    except NoSnapshot as error:
        return fail(error)
    describe(found)
    return 0


def describe(snapshot: Snapshot) -> None:
    """What a snapshot holds, stated rather than assumed."""
    print(f"taken        : {snapshot.to_json()['taken']}")
    print(f"bundle       : {snapshot.bundle[:12]}")
    print(f"firebase.js  : {snapshot.firebase}")
    for path, reading in sorted(snapshot.documents.items()):
        if reading.document is None:
            reason = (reading.error or {}).get("status") or (reading.error or {}).get(
                "message"
            )
            print(f"{path:<24}: HTTP {reading.status}, {reason}")
            continue
        fields = reading.fields or {}
        updated = reading.document.get("updateTime", "?")
        print(f"{path:<24}: {len(fields)} fields, updated {updated}")
    decoded = snapshot.decoded()
    tournament = decoded.get(TOURNAMENT)
    if tournament is not None:
        shop = len(tournament.get("I", []))
        levels = len(tournament.get("LI", []))
        print(
            f"  shop day {tournament.get('S')}, {shop} shop rows, {levels} level-up "
            f"rows; tournament day {tournament.get('T')}, raid day {tournament.get('RD')}"
        )
    variables = decoded.get(VARS)
    if variables is not None and "GameVERSION" in variables:
        print(f"  GameVERSION {variables['GameVERSION']}")
