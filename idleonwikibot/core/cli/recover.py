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
import subprocess

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.extract.source import GameNotFound, find_game
from idleonwikibot.core.store.recover import (
    APP,
    DEPOT,
    DOWNLOAD_PATH,
    STEAM_USER_VAR,
    SWEEP_DAYS,
    cached_manifests,
    console_command,
    find_steamcmd,
    steam_username,
    steamcmd_argv,
    within_sweep,
)
from idleonwikibot.core.store.versions import VersionTable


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
    recover.add_argument(
        "--run",
        action="store_true",
        help="Actually fetch it, with steamcmd. Needs steamcmd installed and "
        "already logged in once by hand -- this never types a password.",
    )
    recover.add_argument(
        "--steamcmd",
        help="Where steamcmd.exe is, if it is somewhere this cannot guess. "
        "PATH and the usual install folders are tried first.",
    )
    recover.add_argument(
        "--username",
        help=f"The Steam account that owns the game, for --run. Defaults to "
        f"${STEAM_USER_VAR}, so it need not be typed or stored here. No "
        f"password: steamcmd caches the session from your own first login.",
    )
    recover.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    if args.run:
        return _fetch(args)
    if args.manifest:
        return _print_command(args)
    return _list(args.days)


def _fetch(args: argparse.Namespace) -> int:
    """Fetch one build, once, with a tool somebody else installed and logged in.

    One build and not a sweep: nobody has established that Steam still serves a
    pruned manifest, and a campaign built on that guess is what the brief warned
    against. One result settles it.
    """
    if not args.manifest:
        return fail("--run needs --manifest <id>. `recover` on its own lists them.")
    steamcmd = find_steamcmd(args.steamcmd)
    if steamcmd is None:
        return fail(
            "steamcmd was not found, and this does not install it.\n"
            "It is Valve's own command-line client, and it ships as a zip with "
            "no installer -- so unzipping it puts nothing on PATH, which is why "
            "typing `steamcmd` does nothing.\n"
            "\n"
            "  1. Get steamcmd.zip from Valve's own page:\n"
            "       https://developer.valvesoftware.com/wiki/SteamCMD\n"
            "  2. Unzip it somewhere. C:\\steamcmd is the convention.\n"
            "  3. Run it once so it updates itself, then log in so it caches\n"
            "     the session -- you type the password, not this:\n"
            "       C:\\steamcmd\\steamcmd.exe +login <your-steam-username>\n"
            "\n"
            "After that --run works unattended and no password is ever typed "
            "here. If you unzipped it elsewhere, pass --steamcmd <path>."
        )
    username = steam_username(args.username)
    if not username:
        return fail(
            f"--run needs a Steam account name. Pass --username, or set "
            f"${STEAM_USER_VAR} once so it need not be typed:\n"
            f"    $env:{STEAM_USER_VAR} = '<your-steam-account>'\n"
            f"There is no password argument and never will be: steamcmd uses "
            f"the session your own first login cached."
        )
    argv = steamcmd_argv(args.manifest, username, steamcmd)
    print("running, with the session your own login cached:")
    print("    " + " ".join(argv))
    print()
    completed = subprocess.run(argv, check=False)
    if completed.returncode != 0:
        return fail(
            f"steamcmd exited {completed.returncode}. If it says the manifest is "
            f"unavailable, that is the answer this task exists to get: Valve has "
            f"pruned {args.manifest} and this build cannot be recovered this way."
        )
    landing = DOWNLOAD_PATH.format(app=APP, depot=DEPOT)
    print()
    print(f"It should be under {landing} in steamcmd's own directory.")
    print("Identify it before believing it -- a filename is not evidence:")
    print("    python -m idleonwikibot extract --bundle <the app.asar> --version <a label>")
    return 0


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
    print("    python -m idleonwikibot extract --bundle <the app.asar> --version <a label>")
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
