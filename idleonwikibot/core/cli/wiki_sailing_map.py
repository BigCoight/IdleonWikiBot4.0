"""``wiki-sailing-map`` -- draw the Sailing map from one build's pictures.

Writes ``exported/<v>/wiki/files/Sailing Map.png`` and a manifest beside it,
and sends nothing. The picture reaches the wiki through ``wiki-files
--generated``, which plans it like any other upload.

It reads the build's images export, so ``images --version <v>`` comes first.
"""

from __future__ import annotations

import argparse
import hashlib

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
from idleonwikibot.core.wiki import sailing_map
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_5.sailing.sailing_island_repo import SailingIslandRepo


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-sailing-map",
        help="Draw the Sailing map from a build's own pictures, numbered, into "
        "the export. Sends nothing.",
    )
    add_version(command)
    add_common(command)
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        _version, resolved = resolve(Archive(args.archive_root), args.version)
        islands = [one for _, one in SailingIslandRepo.load(
            Version(resolved.label, args.sections_root)
        ).items()]
        images = ImageIndex(generated_files.place(args.exported_root / resolved.label / "images"))
        drawn = sailing_map.compose(islands, images)
    except (MissingArtefact, FileNotFoundError, KeyError, sailing_map.MissingPlacement) as error:
        return fail(error)
    folder = args.exported_root / resolved.label / "wiki" / "files"
    manifest = sailing_map.write(drawn, folder, resolved.label)
    print(f"{len(islands)} islands drawn from {len(drawn.assets)} pictures")
    print(f"  {len(drawn.png):,} bytes  sha1 {hashlib.sha1(drawn.png).hexdigest()}")
    print(f"  {folder / sailing_map.FILE}")
    print(f"upload with: wiki-files --version {resolved.label} --generated \"{manifest}\"")
    return 0
