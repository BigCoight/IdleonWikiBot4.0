"""``recover`` -- find a lost build's manifest id, and state the command for it.

The archive holds one capture. Decision 85 said a lost bundle cannot be
re-fetched, and this command exists to test that: Steam serves a depot by
manifest id to an account that owns the game, and Steam's own cache on this
machine already knows some of those ids.

**It never downloads anything.** The fetch is `download_depot` in the Steam
client's own console, against the session already logged in there -- nothing
installed, no credential typed anywhere new. This states the command and prints
where the result lands. Decision 153's shape, applied where the risk is
somebody else's account rather than the archive.
"""

from __future__ import annotations

import argparse

from idleonwikibot.extract.source import GameNotFound, find_game
from idleonwikibot.store.recover import (
    APP,
    DEPOT,
    DOWNLOAD_PATH,
    SWEEP_DAYS,
    cached_manifests,
    console_command,
    within_sweep,
)
from idleonwikibot.store.versions import VersionTable


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    recover = subcommands.add_parser(
        "recover",
        help="Find a lost build's Steam manifest id and print the command to fetch it.",
    )
    recover.add_argument(
        "--manifest",
        help="Print the download command for this manifest id instead of listing.",
    )
    recover.add_argument(
        "--days",
        type=int,
        default=SWEEP_DAYS,
        help=f"How far back to sweep. Default {SWEEP_DAYS}: older builds are a "
        "different game, since the developer renumbered after 2.52.",
    )
    recover.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.manifest:
        return _print_command(args)
    return _list(args.days)


def _list(days: int) -> int:
    """What Steam has already downloaded for this depot, and what it is not."""
    all_found = cached_manifests()
    found = within_sweep(all_found, days)
    installed = _installed_build()
    print(f"app {APP}, depot {DEPOT}")
    if not all_found:
        print("  Steam has no cached manifest for this depot.")
        print("  Manifest ids for older builds are published at")
        print(f"    https://steamdb.info/depot/{DEPOT}/manifests/")
        return 0
    older = len(all_found) - len(found)
    print(
        f"  {len(found)} manifest(s) cached by Steam within {days} days, "
        f"oldest first"
        + (f" ({older} older, left out)" if older else "")
        + ":"
    )
    for manifest in found:
        mark = "  <- the installed build" if manifest.gid == installed else ""
        print(
            f"    {manifest.gid:22} {manifest.when}  "
            f"{manifest.size:,} bytes  {manifest.chunks} chunks{mark}"
        )
    print()
    print("  Sweep them oldest first. That order is what names them: a build")
    print("  states its release and not its hotfix, so the first one stating a")
    print("  release is that release and the next is its `a`. A build whose")
    print("  name is not certain is captured under its hash and named later.")
    others = [m for m in found if m.gid != installed]
    if others:
        count = "one" if len(others) == 1 else str(len(others))
        was = "is" if len(others) == 1 else "are"
        print()
        print(
            f"  {count} of these {was} not the installed build, so {was} a build "
            "this machine no longer has. Which one cannot be read from the "
            "manifest -- it carries no version -- so the answer comes from the "
            "bundle's hash once it is downloaded."
        )
    _known_builds()
    return 0


def _known_builds() -> None:
    """The Steam build ids already written down, since that is what SteamDB indexes."""
    # `steam_build = false` in the table means "never came from Steam", and it
    # arrives here as the string "False", which is truthy. A build id is digits.
    rows = [
        row
        for row in VersionTable().rows()
        if row.steam_build and row.steam_build.isdigit()
    ]
    if not rows:
        return
    print()
    print("  Builds recorded in the version table, with their Steam build ids:")
    for row in rows:
        print(f"    {row.label:8} build {row.steam_build}  sha256 {row.short_hash}")


def _print_command(args: argparse.Namespace) -> int:
    """How to fetch one manifest. Nothing here runs it."""
    landing = DOWNLOAD_PATH.format(app=APP, depot=DEPOT)
    print("Nothing is downloaded by this command. Run this yourself, in the")
    print("Steam client's own console -- it uses the session you are already")
    print("logged into, and installs nothing:")
    print()
    print("    steam://open/console")
    print(f"    {console_command(args.manifest)}")
    print()
    print(f"It lands under  {landing}  in the library Steam downloads to,")
    print("not beside the installed game. What is wanted from it is")
    print("`resources/app.asar`.")
    print()
    print("Identify it before believing it -- a filename is not evidence:")
    print("    python -m idleonwikibot extract <the app.asar> --version <a label>")
    print("  The hash decides which build it is, and the capture refuses a label")
    print("  the build's own data contradicts.")
    return 0


def _installed_build() -> str | None:
    """The manifest id Steam records for the installed build, if it can be read."""
    try:
        install = find_game()
    except GameNotFound:
        return None
    manifest = install.directory.parent.parent / f"appmanifest_{APP}.acf"
    if not manifest.is_file():
        return None
    text = manifest.read_text(encoding="utf-8", errors="replace")
    marker = '"manifest"'
    at = text.find(marker)
    if at < 0:
        return None
    rest = text[at + len(marker) :]
    parts = rest.split('"')
    return parts[1] if len(parts) > 1 else None
