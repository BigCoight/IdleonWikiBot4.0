"""``app`` -- serve the changelog, rule browser and data browser locally.

Read-only, stdlib `http.server`, no new dependency (decisions 42 and 45). It is a
view over the archive and calls the same functions the other commands call.
"""

from __future__ import annotations

import argparse

from idleonwikibot.core.cli.common import add_archive_root


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    app = subcommands.add_parser(
        "app",
        help="Serve the changelog, rule browser and data browser in a browser.",
    )
    app.add_argument("--port", type=int, default=8000, help="Where to listen.")
    app.add_argument(
        "--no-browser",
        action="store_true",
        help="Do not open a browser tab automatically.",
    )
    add_archive_root(app)
    app.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    # Imported here, not at the top: the app's job runner imports
    # `core.cli.progress`, which loads this package, which would load the
    # server it is still in the middle of loading.
    from idleonwikibot.core.app.server import serve

    serve(
        port=args.port,
        archive_root=args.archive_root,
        open_browser=not args.no_browser,
    )
    return 0
