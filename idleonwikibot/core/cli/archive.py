"""``archive`` -- inspect and fill the version archive.

Four subcommands over the one directory that cannot be rebuilt from anything
(decision 50). ``list`` says what is held, ``capture`` files a version that has
already been extracted and exported, ``relabel`` renames one and ``forget``
removes it from the register.

The two that write are deliberately asymmetric about the game's own input files.
``capture`` takes ``--inputs`` opt-in, because back-filling an old version from
the installed Steam files would file today's bundle under that build's identity;
``forget`` takes ``--inputs`` opt-in too, for the opposite reason -- deleting an
archived N.js is irreversible, since Steam overwrites the bundle in place.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.extract.pak import PakError, load_pak
from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.store.archive import Archive, LabelConflict
from idleonwikibot.core.store.capture import CaptureError, GameInputs, capture, identify


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    archive = subcommands.add_parser("archive", help="Inspect and fill the archive.")
    inner = archive.add_subparsers(dest="archive_command", required=True)

    listing = inner.add_parser("list", help="What has been captured, in capture order.")
    add_archive_root(listing)
    listing.set_defaults(handler=run_list)

    _add_capture(inner)
    _add_relabel(inner)
    _add_forget(inner)


def _add_capture(inner: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    grab = inner.add_parser(
        "capture",
        help="Archive a version that has already been extracted and exported.",
    )
    grab.add_argument("--version", required=True, help="A directory under sections/.")
    grab.add_argument(
        "--label", help="What to call it in the archive. Defaults to the version."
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
    drop.add_argument("label", help="Which capture.")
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
    if args.no_label and args.label:
        return fail(
            ValueError(
                "--label and --no-label ask for opposite things. Drop one: "
                "--no-label captures under the hash, --label names it."
            )
        )
    label = None if args.no_label else (args.label or args.version)
    try:
        sha256, _ = identify(args.version, args.sections_root, label or args.version)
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
            version=args.version,
            sections_root=args.sections_root,
            exported_root=args.exported_root,
            inputs=_game_inputs(args),
            manifest_id=args.manifest,
        )
    except (CaptureError, LabelConflict, GameNotFound, PakError) as error:
        return fail(error)
    print(result.render())
    return 0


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
        result = archive.forget(args.label, inputs=args.inputs)
    except KeyError as error:
        return fail(error)
    print(result.render())
    return 0
