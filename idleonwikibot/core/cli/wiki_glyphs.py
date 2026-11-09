"""``wiki-glyphs`` -- the pictures of the game's icon glyphs, from one build.

Writes each icon's file and each whole glyph text's file to
``exported/<v>/wiki/files/``, with a manifest beside each, and sends nothing.
The pictures reach the wiki through ``wiki-files --generated``, which plans them
like any other upload: it looks for each by SHA-1 first and never overwrites
without a go.

It reads the build's images export, so ``images --version <v>`` comes first.
A rule naming a glyph the build's fonts do not hold stops the run: that is a
misread screen font, and the picture it would draw is the wrong one.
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
from idleonwikibot.core.cli.resolve import NotExtracted, add_version, sections_for
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import glyphs, world_maps
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.text.font_glyph_repo import FontGlyphRepo
from idleonwikibot.views.plumbing.glyph_rules import (
    DrawnGlyphRepo,
    DrawnWholeRepo,
    GlyphScreenRepo,
)


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-glyphs",
        help="Cut the game's icon glyphs from a build's fonts, into the export. Sends nothing.",
    )
    add_version(command)
    add_common(command)
    add_exported_root(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        _directory, resolved = sections_for(
            Archive(args.archive_root), args.version, args.sections_root
        )
        version = Version(resolved.label, args.sections_root)
        repo = FontGlyphRepo.load(version)
        wrong = glyphs.missing(DrawnGlyphRepo.load(version), DrawnWholeRepo.load(version),
                                    GlyphScreenRepo.load(version))
        if wrong:
            return fail("glyphs.toml does not match this build's fonts:\n  " + "\n  ".join(wrong))
        images = ImageIndex(generated_files.place(args.exported_root / resolved.label / "images"))
        pictures = glyphs.pictures(images, repo)
    except (MissingArtefact, NotExtracted, FileNotFoundError, KeyError) as error:
        return fail(error)
    folder = args.exported_root / resolved.label / "wiki" / "files"
    manifests = world_maps.write(pictures, folder, resolved.label)
    for one in pictures:
        print(f"  {one.name}: {len(one.png):,} bytes  sha1 {hashlib.sha1(one.png).hexdigest()}")
    print(f"  -> {folder}")
    listed = " ".join(f'"{one}"' for one in manifests)
    print(f"upload with: wiki-files --version {resolved.label} --generated {listed}")
    return 0
