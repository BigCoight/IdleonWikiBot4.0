"""``archive`` -- inspect and fill the version archive.

Six subcommands. Five are over the one directory that cannot be rebuilt from
anything: ``list`` says what is held, ``capture`` files a version that has
already been extracted and exported, ``relabel`` renames one, ``forget``
removes it from the register, and ``event-shop`` writes the event shop edition
of the captures filed before editions were kept.

``rederived`` is the odd one out and sits here because it is read against the
same register. It is over ``generated/cache/rederived/``, which is regenerable
by definition, and it neither reads nor writes an archived byte.

The two that write are deliberately asymmetric about the game's own input files.
``capture`` takes ``--inputs`` opt-in, because back-filling an old version from
the installed Steam files would file today's bundle under that build's identity;
``forget`` takes ``--inputs`` opt-in too, for the opposite reason -- deleting an
archived N.js is irreversible, since Steam overwrites the bundle in place.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from idleonwikibot.core.cli.archive_event_shop import add_event_shop
from idleonwikibot.core.cli.archive_history import add_history
from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.extract.pak import PakError, load_pak
from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archive_edits import LabelConflict
from idleonwikibot.core.store.capture import CaptureError, GameInputs, capture, identify
from idleonwikibot.core.store.naming import CannotName, derive
from idleonwikibot.core.store.rederived_build import part_builds
from idleonwikibot.core.store.rederived_cache import (
    REDERIVED,
    NotOurs,
    is_entry,
    remove_superseded,
    superseded,
)
from idleonwikibot.core.store.stated_version import SECTION


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    archive = subcommands.add_parser("archive", help="Inspect and fill the archive.")
    inner = archive.add_subparsers(dest="archive_command", required=True)

    listing = inner.add_parser("list", help="What has been captured, in capture order.")
    add_archive_root(listing)
    listing.set_defaults(handler=run_list)

    _add_capture(inner)
    _add_relabel(inner)
    _add_forget(inner)
    _add_rederived(inner)
    add_event_shop(inner)
    add_history(inner)


def _add_capture(inner: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    grab = inner.add_parser(
        "capture",
        help="Archive a version that has already been extracted and exported.",
    )
    # `--version` is the name the capture goes under; `--from` is which
    # extracted directory to file. They are two different things and this is the
    # one command that needs both. There is no `--label`: the archive's
    # identity is the hash, so the only thing a person names is the build, and
    # that word is `--version` everywhere.
    grab.add_argument(
        "--version",
        help="What to call this capture, e.g. 1.21. Omit it: the extracted "
        "build states its own version in RANDOlist. Given when that inference "
        "cannot be made -- which is any hotfix of a version already captured, "
        "because the bundle states the base and never the letter.",
    )
    grab.add_argument(
        "--from",
        dest="source_version",
        help="Which directory under sections/ to file. Defaults to --version, "
        "which is the ordinary case; give it when the extraction is named "
        "something else, as a recovered build's is (`1a45d0b87905`).",
    )
    grab.add_argument(
        "--no-label",
        action="store_true",
        help="Capture under the bundle hash and write no row in versions.toml. "
        "For a build nobody can name with certainty -- a recovered one, "
        "usually. The version table means a person has said what a build is "
        "called, and a guess is not that. `archive relabel` names it later.",
    )
    grab.add_argument(
        "--manifest",
        help="The Steam depot manifest id this build came from, recorded so it "
        "can be fetched again. Without it a lost capture can only be found by "
        "matching dates on a web page.",
    )
    grab.add_argument(
        "--inputs",
        action="store_true",
        help="Also archive this version's N.js and default.pak. Reads the Steam "
        "install unless --bundle and --pak say otherwise, and refuses if they "
        "turn out to belong to a different build. `update` does this without "
        "asking; here it is opt-in, because the installed files usually belong "
        "to a different build from the one being back-filled.",
    )
    grab.add_argument(
        "--bundle",
        type=Path,
        help="That version's N.js, for --inputs. The bundle holds the offsets "
        "into the pak, so the pak alone is not enough.",
    )
    grab.add_argument(
        "--pak", type=Path, help="That version's default.pak, for --inputs."
    )
    grab.add_argument(
        "--force",
        action="store_true",
        help="Capture again even if this bundle is already archived.",
    )
    add_exported_root(grab)
    add_archive_root(grab)
    add_common(grab)
    grab.set_defaults(handler=run_capture)


def _add_relabel(inner: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    rename = inner.add_parser(
        "relabel",
        help="Rename a capture. Touches no archived byte -- the label is data.",
    )
    rename.add_argument("old", help="What it is called now.")
    rename.add_argument("new", help="What it should be called.")
    add_archive_root(rename)
    rename.set_defaults(handler=run_relabel)


def _add_forget(inner: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    drop = inner.add_parser(
        "forget",
        help="Remove a capture from the register, without a hand-edit.",
    )
    # `--version`, not a positional and not `--label`: Rule 1's one word per
    # concept. Required, and deliberately so -- this is the only command with no
    # newest-capture default, because "forget the newest thing I captured" is
    # not a request anybody makes by accident and should not be one keystroke.
    drop.add_argument(
        "--version", required=True, help="Which capture to remove from the register."
    )
    drop.add_argument(
        "--inputs",
        action="store_true",
        help="Also delete the archived N.js and default.pak. Irreversible: "
        "Steam overwrites the bundle in place, so nothing can fetch them again. "
        "Without this they are left in place and their paths printed.",
    )
    add_archive_root(drop)
    drop.set_defaults(handler=run_forget)


def run_list(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    entries = archive.entries()
    if not entries:
        print(f"Nothing captured yet in {args.archive_root}.")
        print("Capture what is already extracted:")
        print("    python -m idleonwikibot archive capture --version 1.19")
        return 0
    print(
        f"{'label':<8} {'bundle':<12}  {'steam':<10} {'captured':<19}  "
        f"{'format':<6} {'inputs':<11} held"
    )
    for entry in entries:
        print(entry.summary(archive.open(entry).inputs()))
    print()
    print(f"{len(entries)} capture(s), oldest first. Order is capture order.")
    # The mixed shapes are the point of the column: a capture with no bundle
    # cannot be re-derived, ever, and that is invisible from the counts alone.
    without = [e.label for e in entries if not archive.has_bundle(e.sha256)]
    if without:
        print(
            f"{len(without)} of them archived no bundle and can never be "
            f"re-derived: {', '.join(without)}"
        )
    return 0


def run_capture(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    if args.no_label and args.version:
        return fail(
            ValueError(
                "--version and --no-label ask for opposite things. Drop one: "
                "--no-label captures under the hash, --version names it."
            )
        )
    source_version = args.source_version or args.version
    if source_version is None:
        return fail(
            ValueError(
                "Nothing says which extraction to capture. Give --from (the "
                "directory under sections/) or --version, which is used for "
                "both when the directory is named after the build."
            )
        )

    try:
        label = _capture_label(archive, args, source_version)
    except (CannotName, CaptureError) as error:
        return fail(error)

    try:
        sha256, _ = identify(source_version, args.sections_root, label or source_version)
    except CaptureError as error:
        return fail(error)

    existing = archive.find(sha256)
    if existing is not None and not args.force:
        print(
            f"already captured as {existing.label} ({existing.short_hash}, "
            f"captured {existing.captured})"
        )
        print("Nothing was written. Pass --force to capture it again.")
        return 0

    try:
        result = capture(
            archive,
            label=label,
            version=source_version,
            sections_root=args.sections_root,
            exported_root=args.exported_root,
            inputs=_game_inputs(args),
            manifest_id=args.manifest,
        )
    except (CaptureError, LabelConflict, GameNotFound, PakError) as error:
        return fail(error)
    print(result.render())
    return 0


def _capture_label(
    archive: Archive, args: argparse.Namespace, source_version: str
) -> str | None:
    """What this capture goes under: given, derived, or deliberately nothing.

    Derivation reads the extracted build's own `RANDOlist`, the same evidence
    `update` uses -- but **without** the hotfix lettering `update` gets.
    `update` reads the *installed* build, which is by definition
    the newest thing Steam has, so "the next unused letter" is a safe claim
    there. Here the directory being filed may be a recovered build from any
    point in the sequence, and a wrong letter puts it in the wrong place in
    `versions.toml` -- whose file order **is** the build order the changelog
    reads. So a base version that is already captured stops the command and asks
    for a name, rather than guessing at one that cannot be taken back.

    Raises:
        CannotName: If nothing was given and nothing could be derived. The
            message names both ways out.
    """
    if args.no_label:
        return None
    if args.version:
        return str(args.version)
    rows_path = args.sections_root / source_version / f"{SECTION}.json"
    if not generated_files.exists(rows_path):
        raise CaptureError(
            f"No {SECTION}.json in {rows_path.parent}, so this build's own "
            f"stated version cannot be read. Name it with --version, or file it "
            f"under its hash with --no-label."
        )
    rows: object = json.loads(generated_files.read_bytes(rows_path))
    name = derive(archive, rows, letter=False)
    print(name.render())
    return name.label


def _game_inputs(args: argparse.Namespace) -> GameInputs | None:
    """The game's own files, for a capture to archive alongside its artefacts.

    Opt-in when back-filling an old version, because reaching into the Steam
    install to archive a 2021 build would file the installed bundle under that
    build's identity. `capture` checks the hash and refuses, but refusing is a
    worse outcome than not offering: a capture of an old version has every right
    to succeed without inputs, and 2.28's never existed to archive.

    Raises:
        GameNotFound, PakError: If either file was asked for and cannot be read.
    """
    if not args.inputs:
        return None
    bundle = load_bundle(args.bundle, None)
    return GameInputs(bundle=bundle.data, pak=load_pak(path=args.pak))


def run_relabel(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        short = archive.relabel(args.old, args.new)
    except (KeyError, LabelConflict) as error:
        return fail(error)
    print(f"{args.old} -> {args.new}  ({short})")
    print(f"One line changed in {archive.versions.path}. No archived byte moved.")
    return 0


def run_forget(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        result = archive.forget(args.version, inputs=args.inputs)
    except KeyError as error:
        return fail(error)
    print(result.render())
    return 0


def _add_rederived(inner: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    cache = inner.add_parser(
        "rederived",
        help="What the re-derivation cache holds, and which of it can be served.",
    )
    cache.add_argument(
        "--cache-root",
        type=Path,
        default=REDERIVED,
        help="Where the re-derived captures are cached. The default is inside "
        "generated/, which is regenerable; a checkout that shares an archive "
        "with another one does not share this.",
    )
    cache.add_argument(
        "--prune",
        action="store_true",
        help="Remove every entry no run can serve. An entry is served only while "
        "the format and renderer versions recorded beside it are the ones this "
        "code writes, so a superseded one is a rebuild nobody will ask for "
        "rather than history. Removes; never re-derives.",
    )
    cache.set_defaults(handler=run_rederived)


def run_rederived(args: argparse.Namespace) -> int:
    """List the cache, and on ``--prune`` remove what cannot be served.

    Listing is the default because the sizes are the argument for the removal:
    on 2026-09-06 seven of nine entries could not be served and were 755.1 MB of
    1,008.8 MB. A command that deleted three quarters of a directory without
    first being able to say what it would delete is one nobody runs twice.
    """
    root = args.cache_root
    if not root.is_dir():
        print(f"No re-derivation cache at {root}. Nothing has been re-derived here.")
        return 0

    entries = sorted(one for one in root.iterdir() if is_entry(one))
    stale = dict(superseded(root))
    print(f"{'bundle':<14} {'size':>10}  state")
    for work in entries:
        state = stale.get(work, "usable")
        print(f"{work.name:<14} {_size(work) / 1e6:>7.1f} MB  {state}")
    # Over the entries and not over the root: a run's unfinished workings sit
    # beside them, and counting those here would report bytes as cache that no
    # prune will ever take out.
    total = sum(_size(work) for work in entries)
    print()
    print(
        f"{len(entries)} entr(y/ies), {total / 1e6:.1f} MB; "
        f"{len(stale)} of them cannot be served"
    )

    # Listed and never removed: a build takes the entry's name by rename only
    # when it is whole, so a run that died left one of these, and the pid in the
    # name may belong to a run still going. `part_builds` carries that rule.
    unfinished = part_builds(root)
    if unfinished:
        print()
    for work in unfinished:
        print(f"{work.name:<32} {_size(work) / 1e6:>7.1f} MB  unfinished, serves nobody")

    if not args.prune:
        if stale:
            print("Remove them with --prune. Nothing is re-derived by doing so.")
        return 0
    try:
        gone = remove_superseded(root, progress=lambda line: print(f"  {line}"))
    except NotOurs as error:
        return fail(error)
    left = sum(_size(work) for work in root.iterdir() if is_entry(work))
    print(f"{gone.render()} across {len(gone.entries)} entr(y/ies)")
    print(f"{total / 1e6:.1f} MB -> {left / 1e6:.1f} MB")
    return 0


def _size(work: Path) -> int:
    """How many bytes one directory holds."""
    return sum(one.stat().st_size for one in work.rglob("*") if one.is_file())
