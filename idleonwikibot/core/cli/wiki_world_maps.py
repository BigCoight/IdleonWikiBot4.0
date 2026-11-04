"""``wiki-world-maps`` -- the world maps and their node glyphs, from one build.

Writes the seven ``<World> Area Map.png`` files and the two node glyphs to
``exported/<v>/wiki/files/``, with a manifest beside each, and sends nothing.
The pictures reach the wiki through ``wiki-files --generated``, which plans them
like any other upload.

It reads the build's images export, so ``images --version <v>`` comes first.
"""

from __future__ import annotations

import argparse
import hashlib

from PIL import Image

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.cli.resolve import add_version, resolve
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import world_maps
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.general.maps.area import PICTURE


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-world-maps",
        help="Draw the world maps and their node glyphs from a build's own pictures, "
        "into the export. Sends nothing.",
    )
    add_version(command)
    add_common(command)
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        _found, resolved = resolve(Archive(args.archive_root), args.version)
        version = Version(resolved.label, args.sections_root)
        images = ImageIndex(generated_files.place(args.exported_root / resolved.label / "images"))
        maps = world_maps.worlds(images)
        glyphs = world_maps.glyphs(images, world_maps.boxes(version))
    except (MissingArtefact, FileNotFoundError, KeyError) as error:
        return fail(error)
    for one in maps:
        size = Image.open(images.root / images.written[one.assets[0]]).size
        if size != PICTURE:
            return fail(
                f"{one.assets[0]} is {size[0]} x {size[1]}; Module:Area/data.json "
                f"publishes {PICTURE[0]} x {PICTURE[1]}, so its nodes would be misplaced"
            )
    folder = args.exported_root / resolved.label / "wiki" / "files"
    manifests = world_maps.write([*maps, *glyphs], folder, resolved.label)
    for one in [*maps, *glyphs]:
        print(f"  {one.name}: {len(one.png):,} bytes  sha1 {hashlib.sha1(one.png).hexdigest()}")
    print(f"  -> {folder}")
    listed = " ".join(f'"{one}"' for one in manifests)
    print(f"upload with: wiki-files --version {resolved.label} --generated {listed}")
    return 0
