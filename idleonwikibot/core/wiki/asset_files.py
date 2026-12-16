"""Which wiki file holds each game picture: writes ``overrides/wiki/asset_files.toml``.

    python -m idleonwikibot.core.wiki.asset_files [--version 1.23]

Each game picture is the images export's file for an internal asset path
(``exported/<v>/images/_index.json``). A wiki file holds that picture when its
bytes are the same: the wiki's SHA-1 (``list=allimages``, read-only) equals the
exported file's. A subject names the asset and finds the wiki's file here with
:func:`asset_file`, so a picture the game holds needs no name written by hand.

Rerun after files are uploaded: an asset with no wiki file is absent, and
:func:`missing` lists those a page asks for. Where several wiki files hold the
same bytes, the first by name is kept.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Iterable
from pathlib import Path

from idleonwikibot.core.store import generated_files
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.files import scenery_animations
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.overrides import path_of
from idleonwikibot.views.picture_index import asset_files_held

NAME = "asset_files"


def wiki_hashes(wiki: Wiki) -> dict[str, str]:
    """Every wiki file's SHA-1, to the first file name holding it."""
    found: dict[str, str] = {}
    params = {"action": "query", "list": "allimages", "ailimit": "500", "aiprop": "sha1"}
    while True:
        answer = wiki._call(params)
        for one in answer["query"]["allimages"]:
            name = str(one["name"]).replace("_", " ")
            if one["sha1"] not in found or name < found[one["sha1"]]:
                found[one["sha1"]] = name
        more = answer.get("continue")
        if not more:
            return found
        params = {**params, **{key: str(value) for key, value in more.items()}}


def game_hashes(version: str, root: Path = EXPORTED_ROOT) -> dict[str, str]:
    """Each internal asset path the images export wrote, and each scenery animation (``scenery/<name>``),
    to its file's SHA-1."""
    images = generated_files.place(root / version / "images")
    index = json.loads(generated_files.read_bytes(images / "_index.json"))
    found = {asset: hashlib.sha1((images / written).read_bytes()).hexdigest()
             for asset, written in index["written"].items() if (images / written).is_file()}
    for asset, written in scenery_animations(images).items():
        found.setdefault(asset, hashlib.sha1((images / written).read_bytes()).hexdigest())
    return found


def _quoted(text: str) -> str:
    return json.dumps(text, ensure_ascii=False)


def render(version: str, held: dict[str, str]) -> str:
    lines = [
        "# NOT CHECKABLE: how the wiki writes or pictures something this project holds;"
        " a claim about the wiki, not the game.",
        "#",
        "# Which wiki file holds each game picture, by the asset's internal path.",
        "#",
        "# WRITTEN BY CODE: `python -m idleonwikibot.core.wiki.asset_files`, which",
        "# compares each picture the images export wrote with the wiki's files by",
        "# SHA-1. Rerun it after files are uploaded; an edit here is overwritten.",
        f"# Read from build {version}.",
        "",
        "[files]",
        *(f"{_quoted(asset)} = {_quoted(name)}" for asset, name in sorted(held.items())),
        "",
    ]
    return "\n".join(lines)


def _files() -> dict[str, str]:
    return asset_files_held()


def asset_file(asset: str) -> str | None:
    """The wiki file holding the game's picture ``asset`` (an internal path), or None."""
    return _files().get(asset)


def item_picture(internal: str) -> str | None:
    """The wiki file holding an item's own picture, as the game draws it (``assets/data/<internal>.png``), or None."""
    return asset_file(f"assets/data/{internal}.png")


def missing(assets: Iterable[str]) -> list[str]:
    """The assets no wiki file holds yet, for an upload."""
    return sorted({one for one in assets if one not in _files()})


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="asset_files", description=__doc__.splitlines()[0])
    parser.add_argument("--version", default="1.23")
    args = parser.parse_args(argv)
    on_wiki = wiki_hashes(Wiki(DEFAULT_API))
    held = {asset: on_wiki[sha] for asset, sha in game_hashes(args.version).items() if sha in on_wiki}
    path_of(NAME).write_text(render(args.version, held), encoding="utf-8")
    print(f"{len(held)} game pictures held by a wiki file, of {len(on_wiki)} wiki files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
