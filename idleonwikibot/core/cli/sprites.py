"""``sprites`` -- cut a captured version's sprite sheets into animations.

A monster ships as one strip of thirty-odd frames. This writes the three
animations the game's own markers divide that strip into, as GIFs, beside the
sheet in ``images/Enemies/Sprites/<world>/``.

The NPCs are cut in the same run and reported separately, into
``images/Npc/Sprites/``, and so is the scenery (a forge, a chest, a shop, the
reef's fish), into ``images/Scenery/Sprites/<actor type>/``, the attacks, trapped critters,
popups and coins, into ``images/Effects/Sprites/<actor type>/``, and the player's body,
skill effects and gear, into ``images/Player/Sprites/`` (:mod:`store.player_sprites`). They are a different job wearing the same coat: a
monster's strip has to have its grid worked out and its three animations found
by two markers, while an NPC animation states its own grid and is one animation
whole. See :mod:`store.npcs`.

Separate from ``images`` rather than folded into it: cutting 223 sheets is
minutes of work that the great majority of image exports do not want, and a
command that got slower for everyone to serve one output is the kind of thing
nobody notices until they are waiting for it.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from idleonwikibot.core.cli.common import (
    add_archive_root,
    add_common,
    add_exported_root,
    fail,
)
from idleonwikibot.core.cli.progress import counter
from idleonwikibot.core.cli.resolve import add_version, resolve
from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.pak import PakError, load_pak
from idleonwikibot.core.extract.source import GameNotFound, load_bundle
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.blobs import ImageCache
from idleonwikibot.core.store.coins import export_version_coins
from idleonwikibot.core.store.doubled import export_doubled
from idleonwikibot.core.store.images import NoPictures, Pictures
from idleonwikibot.core.store.npcs import (
    NoNpcs,
    export_version_npcs,
    export_version_scenery,
)
from idleonwikibot.core.store.player_sprites import export_version_player
from idleonwikibot.core.store.sprites.export import export_version_sprites
from idleonwikibot.core.store.sprites.report import write_report
from idleonwikibot.core.tools.scenes.animated_crop import export_version_cuts


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    sprites = subcommands.add_parser(
        "sprites",
        help="Cut a captured version's sprite sheets into animated GIFs.",
        description=(
            "Cut a captured version's sprite sheets into animated GIFs: monsters, NPCs, scenery, effects, and the "
            "player's body, skill effects and gear under images/Player/Sprites/ (Player, Skills, Weapons, "
            "Helmets, Capes, Shirts), each gear picture named after its item, every frame listed in that "
            "folder's _index.json."
        ),
    )
    add_version(sprites)
    sprites.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js, when cutting from a pak that is not archived.",
    )
    sprites.add_argument(
        "--pak",
        type=Path,
        help="An explicit default.pak, taking priority over the archived one.",
    )
    sprites.add_argument(
        "--include-suspect",
        action="store_true",
        help=(
            "Also write the cuts that do not look like the ones known to be "
            "right. Off by default: a monster sliced down the middle looks "
            "exactly like a good animation until somebody opens it."
        ),
    )
    sprites.add_argument(
        "--report",
        action="store_true",
        help=(
            "Also write reports/sprite-grids.md, listing every sheet's grid and "
            "every sheet no grid could be found for."
        ),
    )
    add_exported_root(sprites)
    add_archive_root(sprites)
    add_common(sprites)
    sprites.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    try:
        version, resolved = resolve(archive, args.version)
    except MissingArtefact as error:
        return fail(error)
    resolved.report()
    if version is None:
        return fail(
            f"{args.version} is not a capture, and this command reads archived "
            f"artefacts rather than a bundle, so there is nothing to fall back "
            f"to."
        )
    args.version = resolved.label
    destination: Path = args.exported_root / args.version

    pak = manifest = None
    if args.pak is not None or args.bundle is not None:
        try:
            source = load_bundle(args.bundle, None)
            pak = load_pak(path=args.pak)
        except (GameNotFound, PakError) as error:
            return fail(error)
        manifest = read_manifest(source.data)

    # The scene cuts read the whole bundle for their maps, as long a wait as every other sheet together.
    with ProcessPoolExecutor(1) as beside:
        cutting = beside.submit(export_version_cuts, archive, version.entry, destination, args.sections_root)
        try:
            bar = counter("sheets")
            result = export_version_sprites(
                Pictures(archive, ImageCache(), pak, manifest),
                version,
                destination,
                include_suspect=args.include_suspect,
                progress=bar,
                archive=archive,
            )
        except (MissingArtefact, NoPictures, ValueError) as error:
            return fail(error)
        print(result.render())
        if args.report:
            print(f"report -> {write_report(args.version, result)}")

        try:
            bar = counter("npcs")
            npcs = export_version_npcs(
                Pictures(archive, ImageCache(), pak, manifest),
                version,
                destination,
                progress=bar,
            )
        except (MissingArtefact, NoPictures, NoNpcs, ValueError) as error:
            return fail(error)
        print(npcs.render())
        try:
            bar = counter("scenery")
            scenery = export_version_scenery(
                Pictures(archive, ImageCache(), pak, manifest),
                version,
                destination,
                progress=bar,
            )
        except (MissingArtefact, NoPictures, NoNpcs, ValueError) as error:
            return fail(error)
        for one in scenery:
            print(one.render().replace("NPC animations", "scenery animations"))
        try:
            player = export_version_player(
                Pictures(archive, ImageCache(), pak, manifest), version, destination,
                progress=counter("player"),
            )
        except (MissingArtefact, NoPictures, NoNpcs, ValueError) as error:
            return fail(error)
        print(player.render())
        try:
            coins = export_version_coins(
                Pictures(archive, ImageCache(), pak, manifest), version, destination
            )
        except (MissingArtefact, NoPictures, NoNpcs, ValueError) as error:
            return fail(error)
        print(f"coins -> {coins}")
        cuts = cutting.result()
        print(cuts.render())
    doubled = export_doubled(destination, args.version, args.sections_root)
    print(f"{len(doubled)} pictures written at twice their size")
    return 0

