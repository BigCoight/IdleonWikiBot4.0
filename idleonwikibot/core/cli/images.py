"""``images`` -- write a captured version's art out under names a person can read.

The archive stores every picture content-addressed, which is what lets a redrawn
icon be spotted (decision 30) but leaves the files named by their hash. This
command reverses that for one capture, using the asset catalogue's names.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot.core.cli.common import add_archive_root, add_exported_root, fail
from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.pak import PakError, load_pak
from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.store.archive import Archive, MissingArtefact
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.images import NoPictures, export_version_images


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    images = subcommands.add_parser(
        "images",
        help="Write a captured version's art out under readable names.",
    )
    images.add_argument("--version", required=True, help="A captured label.")
    images.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js, when exporting from a pak that is not archived.",
    )
    images.add_argument(
        "--pak",
        type=Path,
        help="An explicit default.pak, taking priority over the archived one.",
    )
    add_exported_root(images)
    add_archive_root(images)
    images.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        version = archive.by_label(args.version)
    except KeyError as error:
        return fail(error)

    pak = manifest = None
    if args.pak is not None or args.bundle is not None:
        try:
            source = load_bundle(args.bundle, None)
            pak = load_pak(path=args.pak)
        except (GameNotFound, PakError) as error:
            return fail(error)
        manifest = read_manifest(source.data)

    try:
        result = export_version_images(
            archive,
            version.entry,
            version.read(Artefact.ASSETS),
            version.asset_names(),
            args.exported_root / args.version,
            ImageCache(),
            pak=pak,
            manifest=manifest,
            entry_categories=version.asset_categories(),
        )
    except (MissingArtefact, NoPictures, ValueError) as error:
        return fail(error)
    print(result.render())
    return 0
