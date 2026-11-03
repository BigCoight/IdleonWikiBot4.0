"""``wiki-star-maps`` -- the star charts and the constellation maps, from one build.

Writes the pictures of either form to ``exported/<v>/wiki/files/``, with a
manifest beside each, and sends nothing:

- ``generated``: each chart with every sign unlocked and labelled with the
  wiki's number, and each world's map with its constellations drawn on;
- ``overlay``: each chart's background, the sign icons, and each
  constellation's own picture, for ``Module:StarSigns`` and
  ``Module:AreaMapDisplay`` to place.

The generated charts read their labels from the wiki's ``Data:Star Signs Notes``;
nothing else is read from the wiki. It reads the build's images export, so
``images --version <v>`` comes first.
"""

from __future__ import annotations

import argparse
import hashlib
import re

from PIL import Image

from idleonwikibot.core.cli.common import (
    add_api,
    add_archive_root,
    add_common,
    add_exported_root,
    api_for,
    fail,
)
from idleonwikibot.core.cli.resolve import add_version, resolve
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.wiki import star_charts, world_maps
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.core.wiki.world_maps import Picture
from idleonwikibot.repos._core.overrides import maps_per_world
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.map_portal_repo import MapPortalRepo
from idleonwikibot.repos.world_1.star_signs.star_chart_constellation_repo import (
    StarChartConstellationRepo,
)
from idleonwikibot.repos.world_1.star_signs.star_sign_repo import StarSignRepo

#: The notes page the generated charts take their labels from.
NOTES = "Data:Star Signs Notes"


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    command = subcommands.add_parser(
        "wiki-star-maps",
        help="Draw the star charts and the constellation maps from a build's own "
        "pictures, in either form, into the export. Sends nothing.",
    )
    add_version(command)
    add_common(command)
    add_exported_root(command)
    add_archive_root(command)
    add_api(command)
    command.add_argument(
        "--form", choices=("generated", "overlay", "both"), default="both",
        help="Which form's pictures to write.",
    )
    command.add_argument(
        "--chart", nargs="+", default=[], choices=[one.name for one in star_charts.CHARTS],
        help="The charts to draw. Omit for all three.",
    )
    command.add_argument(
        "--world", nargs="+", type=int, default=[], choices=sorted(world_maps.FILES),
        help="The worlds whose constellations to draw. Omit for every world that has one.",
    )
    command.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        _version, resolved = resolve(Archive(args.archive_root), args.version)
        version = Version(resolved.label, args.sections_root)
        images = ImageIndex(generated_files.place(args.exported_root / resolved.label / "images"))
        charts = [one for one in star_charts.CHARTS if not args.chart or one.name in args.chart]
        by_world = _constellations(version)
        worlds = [one for one in sorted(by_world) if not args.world or one in args.world]
        pictures: list[Picture] = []
        if args.form in ("generated", "both"):
            labels = _labels(Wiki(api_for(args.api)))
            signs = _signs(version, labels)
            pictures += [star_charts.chart_picture(chart, signs, images) for chart in charts]
            pictures += [
                star_charts.world_picture(
                    world, by_world[world], images,
                    world_maps.FILES[world].replace("Area Map", "Constellations Map"),
                )
                for world in worlds
            ]
        if args.form in ("overlay", "both"):
            pictures += [star_charts.background(chart, images) for chart in charts]
            pictures += [
                one for one in star_charts.icons(images)
                if any(one.assets[0] in (chart.icon(chart.first + 1), chart.icon(chart.first + chart.cosmos))
                       for chart in charts)
            ]
            pictures += star_charts.frames([one for world in worlds for one in by_world[world]], images)
    except (MissingArtefact, FileNotFoundError, KeyError, WikiError) as error:
        return fail(error)
    for chart in charts:
        for key, size in (
            (chart.background, star_charts.PICTURE),
            (chart.icon(chart.first + 1), star_charts.ICON),
            (chart.icon(chart.first + chart.cosmos), chart.cosmos_size),
        ):
            found = Image.open(images.root / images.written[key]).size
            if found != size:
                return fail(f"{key} is {found[0]} x {found[1]}; the data page publishes "
                            f"{size[0]} x {size[1]}, so the chart would be drawn wrong")
    folder = args.exported_root / resolved.label / "wiki" / "files"
    manifests = world_maps.write(pictures, folder, resolved.label)
    for one in pictures:
        print(f"  {one.name}: {len(one.png):,} bytes  sha1 {hashlib.sha1(one.png).hexdigest()}")
    print(f"  -> {folder}")
    listed = " ".join(f'"{one}"' for one in manifests)
    print(f"upload with: wiki-files --version {resolved.label} --generated {listed}")
    return 0


def _labels(wiki: Wiki) -> dict[str, str]:
    """The wiki's number for each sign, column 1 of its notes, by the sign's name."""
    text = wiki.read(NOTES) or ""
    return {
        found.group(1).strip(): found.group(2).strip()
        for found in re.finditer(r"\{\{TableNote\|signs\|([^|}]*)\|1=([^|}]*)", text)
    }


def _signs(version: Version, labels: dict[str, str]) -> list[star_charts.Sign]:
    out = []
    for one in StarSignRepo.load(version).as_list:
        if one.interface_row is None:
            continue
        name = str(one.name).replace("_", " ").strip()
        out.append(star_charts.Sign(int(one.interface_row), int(one.x), int(one.y), labels.get(name, "")))
    return out


def _constellations(version: Version) -> dict[int, list[star_charts.Constellation]]:
    """Each world's constellations, at the centres of their maps' nodes."""
    per_world = maps_per_world()
    places = MapPortalRepo.load(version)
    box_of = world_maps.boxes(version)
    out: dict[int, list[star_charts.Constellation]] = {}
    for row, one in enumerate(StarChartConstellationRepo.load(version).as_list):
        if one.name.startswith("Filler"):
            continue
        index = int(one.map_index)
        place = places.get(str(index))
        if place is None or place.world_map_label_x is None:
            continue
        glyph = world_maps.glyph_for(index, per_world)
        x, y = world_maps.node_at(int(place.world_map_label_x), int(place.world_map_label_y or 0), glyph)
        letters = one.name.rstrip("0123456789")
        label = f"{letters}-{one.name[len(letters):]}"
        out.setdefault(index // per_world + 1, []).append(
            star_charts.Constellation(row, label, x + box_of[glyph.character][2] // 2, y + box_of[glyph.character][3] // 2)
        )
    return out
