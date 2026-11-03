"""``wiki-lab-board`` -- the Laboratory mainframe board's pictures, from one build.

Writes the board's background, the Prism, every node (its icon in its frame) and
every jewel to ``exported/<v>/wiki/files/``, with a manifest beside each, and
sends nothing. ``Module:Laboratory``'s ``p.board`` places them from
``Module:Laboratory/data.json``, whose ``board`` names the same files.

It reads the build's images export, so ``images --version <v>`` comes first, and
the build's code facts, so ``extract --facts-only`` does.
"""

from __future__ import annotations

import argparse
import hashlib
import io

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
from idleonwikibot.core.wiki import lab_board, world_maps
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_4.laboratory.lab_board_facts import LabBoardFacts
from idleonwikibot.repos.world_4.laboratory.laboratory_rules import LaboratoryRules
from idleonwikibot.subjects.world_4.laboratory import laboratory


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-lab-board",
        help="Draw the Laboratory mainframe board's pictures from a build's own pictures, "
        "into the export. Sends nothing.",
    )
    add_version(command)
    add_common(command)
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        _version, resolved = resolve(Archive(args.archive_root), args.version)
        source = Source.for_version(Version(resolved.label, args.sections_root))
        images = ImageIndex(generated_files.place(args.exported_root / resolved.label / "images"))
        layout = source.repo(LaboratoryRules).only(LabBoardFacts)
        if layout is None:
            return fail("the build has no lab_board code fact: run extract --facts-only first")
        board = laboratory.board(source)
        pictures = [lab_board.background(images, int(board["width"])), lab_board.prism(images)]
        pictures += [lab_board.node(images, one["number"], one["name"], layout.node_inset) for one in board["nodes"]]
        pictures += [lab_board.jewel(images, one["number"], one["name"]) for one in board["jewels"]]
    except (MissingArtefact, FileNotFoundError, KeyError) as error:
        return fail(error)
    drawn = Image.open(io.BytesIO(pictures[0].png)).size[1]
    if drawn != lab_board.HEIGHT:
        return fail(f"the background layers are {drawn} px high; the data page publishes "
                    f"{lab_board.HEIGHT}, so the board would be drawn wrong")
    folder = args.exported_root / resolved.label / "wiki" / "files"
    manifests = world_maps.write(pictures, folder, resolved.label)
    for one in pictures:
        print(f"  {one.name}: {len(one.png):,} bytes  sha1 {hashlib.sha1(one.png).hexdigest()}")
    print(f"  -> {folder}")
    listed = " ".join(f'"{one}"' for one in manifests)
    print(f"upload with: wiki-files --version {resolved.label} --generated {listed}")
    return 0
