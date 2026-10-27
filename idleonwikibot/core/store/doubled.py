"""Game pictures the wiki shows at twice their size, written doubled by the export.

Which ones is ``overrides/wiki/doubled_pictures.toml``: each family names an asset
pattern (``assets/data/CaveBoss{n}.png``) and the wiki file each member goes to.
Every asset of the build's images export that matches is written at twice its
size, nearest-neighbour, to ``images/Doubled/<asset name>.png``.

A family's ``limit`` names how many members the game uses, read from the build
(:data:`LIMITS`): the game ships placeholder art past its last lore boss
(``CaveBoss10`` on is the first boss with a number painted on), and that is
not published.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from idleonwikibot.core.export.images import IMAGES_DIR
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.overrides import load

NAME = "doubled_pictures"


def _lore_bosses(version: str, sections_root: Path = SECTIONS_ROOT) -> int:
    """How many tunnels have a lore boss: a rock at the tunnel's boss depth. The game
    names tunnels past its last one (``Name11``) with no rocks in them."""
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.repos._core.version import Version
    from idleonwikibot.repos.world_7.spelunking.spelunking_discovery_repo import (
        SpelunkingDiscoveryRepo,
    )
    from idleonwikibot.repos.world_7.spelunking.spelunking_tunnel_repo import (
        SpelunkingTunnelRepo,
    )

    source = Source.for_version(Version(version, sections_root))
    tunnels = source.repo(SpelunkingTunnelRepo).as_list
    rocks = source.repo(SpelunkingDiscoveryRepo).as_list
    return sum(1 for at, one in enumerate(tunnels)
               if any(rock.tunnel == at and rock.minimum_depth == one.boss_depth for rock in rocks))


#: How many members of a family the game uses, by the name a family's ``limit`` gives.
LIMITS: dict[str, Callable[[str, Path], int]] = {"spelunking_lore_bosses": _lore_bosses}

#: Where the doubled pictures go under a build's images export.
FOLDER = "Doubled"


@dataclass(frozen=True, slots=True)
class Doubled:
    """One member of a family: the game's asset, the exported path and the wiki file."""

    asset: str
    path: str
    file: str


def members(images: Path, version: str, sections_root: Path = SECTIONS_ROOT) -> list[Doubled]:
    """Every asset of the images export that a family names, with its wiki file,
    up to the family's limit on this build."""
    written = json.loads((images / "_index.json").read_text(encoding="utf-8"))["written"]
    found = []
    for family in load(NAME).get("family", []):
        pattern = re.compile(re.escape(family["asset"]).replace(re.escape("{n}"), r"(\d+)") + "$")
        most = LIMITS[family["limit"]](version, sections_root) if "limit" in family else None
        for asset in sorted(written):
            matched = pattern.match(asset)
            if matched is None:
                continue
            n = int(matched.group(1))
            if most is not None and n >= most:
                continue
            name = asset.rsplit("/", 1)[-1]
            found.append(Doubled(asset, f"{FOLDER}/{name}", family["file"].format(n=n, number=n + 1)))
    return found


def export_doubled(destination: Path, version: str, sections_root: Path = SECTIONS_ROOT) -> list[Doubled]:
    """Write every family member doubled under ``destination`` (a build's export root),
    reading the build's sections under ``sections_root``."""
    images = destination / IMAGES_DIR
    written = json.loads((images / "_index.json").read_text(encoding="utf-8"))["written"]
    done = []
    for one in members(images, version, sections_root):
        picture = Image.open(images / written[one.asset]).convert("RGBA")
        target = images / one.path
        target.parent.mkdir(parents=True, exist_ok=True)
        picture.resize((picture.width * 2, picture.height * 2), Image.Resampling.NEAREST).save(target)
        done.append(one)
    return done
