"""Which bonus pictures the wiki holds: writes ``overrides/wiki/bonus_pictures.toml``.

``Module:Bonuses/data.json`` names a picture for a bonus only where the wiki
already holds the file, so a list never draws a broken file link. The data page
is built without the wiki, so the files the wiki holds are recorded here, read
from the wiki's own file list (``list=allimages``, read-only). Each candidate is
the file a bonus's system names it by (``overrides/wiki/bonus_systems.toml``'s
``picture``); one the wiki lacks is left out and listed, for an upload with the
maintainer's go.

    python -m idleonwikibot.core.wiki.bonus_pictures --version 1.22
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.bonuses import picture_candidates
from idleonwikibot.repos.overrides import path_of
from idleonwikibot.repos.version import Version

HEADER = """\
# The bonus pictures the wiki holds, by file name.
#
# WRITTEN BY CODE: `python -m idleonwikibot.core.wiki.bonus_pictures`, which reads
# the wiki's file list and keeps each file a bonus's system names it by
# (overrides/wiki/bonus_systems.toml, `picture`) that the wiki has. Rerun it after
# pictures are uploaded; an edit here is overwritten by the next run.
#
# Module:Bonuses/data.json names a picture only where it is listed here, so a
# list never draws a broken file link.
"""


def wiki_files(wiki: Wiki) -> set[str]:
    """Every file name the wiki holds, without ``File:``, read page by page."""
    names: set[str] = set()
    params = {"action": "query", "list": "allimages", "ailimit": "500"}
    while True:
        got = wiki._call(params)
        names.update(str(one["name"]).replace("_", " ") for one in got["query"]["allimages"])
        if "continue" not in got:
            return names
        params = {**params, **got["continue"]}


def render(held: set[str]) -> str:
    lines = [HEADER, "files = ["]
    lines += [f'    "{name}",' for name in sorted(held)]
    lines.append("]")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.22")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    args = parser.parse_args(argv)
    wanted = picture_candidates(Source.for_version(Version(args.version, args.sections_root)))
    files = wiki_files(Wiki(DEFAULT_API))
    held = wanted & files
    path_of("bonus_pictures").write_text(render(held), encoding="utf-8")
    print(f"{len(held)} of {len(wanted)} candidate pictures are on the wiki")
    for name in sorted(wanted - files)[:40]:
        print("  missing:", name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
