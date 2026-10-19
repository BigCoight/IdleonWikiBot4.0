"""Which bonus pictures the wiki holds: writes ``overrides/wiki/bonus_pictures.toml``.

``Module:Bonuses/data.json`` names a picture for a bonus only where the wiki
already holds the file, so a list never draws a broken file link. The data page
is built without the wiki, so the files the wiki holds are recorded here, read
from the wiki's own file list (``list=allimages``, read-only). Each candidate is
the file a bonus's system names it by (``overrides/wiki/bonus_systems.toml``'s
``picture``); one the wiki lacks is left out and listed, for an upload with the
maintainer's go. A name the wiki lacks that differs from exactly one of its
files only in case or punctuation (``Book of the Wise`` and ``Book Of The
Wise``) is recorded as an alias of that file, as is each entry of
``overrides/wiki/bonus_picture_aliases.toml`` whose file the wiki holds.

    python -m idleonwikibot.core.wiki.bonus_pictures --version 1.22
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.overrides import load, path_of
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.bonuses import picture_candidates

HEADER = """\
# The bonus pictures the wiki holds, by file name.
#
# WRITTEN BY CODE: `python -m idleonwikibot.core.wiki.bonus_pictures`, which reads
# the wiki's file list and keeps each file a bonus's system names it by
# (overrides/wiki/bonus_systems.toml, `picture`) that the wiki has. Rerun it after
# pictures are uploaded; an edit here is overwritten by the next run.
#
# Module:Bonuses/data.json names a picture only where it is listed here, so a
# list never draws a broken file link. `aliases` maps a name the wiki lacks to
# the one file that differs from it only in case or punctuation.
"""


def wiki_files(wiki: Wiki) -> set[str]:
    """Every file name the wiki holds, without ``File:``, read page by page:
    its files, and its file redirects, which a file link draws as their target."""
    names: set[str] = set()
    for params in ({"action": "query", "list": "allimages", "ailimit": "500"},
                   {"action": "query", "list": "allpages", "apnamespace": "6", "apfilterredir": "redirects",
                    "aplimit": "500"}):
        listed = str(params["list"])
        while True:
            got = wiki._call(params)
            for one in got["query"][listed]:
                names.add(str(one["name"] if listed == "allimages" else one["title"].partition(":")[2]).replace("_", " "))
            if "continue" not in got:
                break
            params = {**params, **got["continue"]}
    return names


def loose(name: str) -> str:
    """A file name with case and everything but letters and digits dropped."""
    return re.sub(r"[^a-z0-9]", "", name.lower())


def aliases(wanted: set[str], files: set[str]) -> dict[str, str]:
    """Each wanted name the wiki lacks, to the one file it matches loosely or
    the file a hand-written entry names."""
    by_loose: dict[str, list[str]] = defaultdict(list)
    for name in files:
        by_loose[loose(name)].append(name)
    found = {}
    for name in sorted(wanted - files):
        matched = by_loose.get(loose(name), [])
        if len(matched) == 1:
            found[name] = matched[0]
    for name, held in load("bonus_picture_aliases").get("aliases", {}).items():
        # A value names the wiki's file, or the game's asset (``assets/...``) whose file the asset map finds.
        file = asset_file(str(held)) if str(held).startswith("assets/") else held
        if name in wanted and name not in files and file in files:
            found[str(name)] = str(file)
    return found


def _quoted(text: str) -> str:
    """A TOML basic string."""
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(held: set[str], alias: dict[str, str] | None = None) -> str:
    lines = [HEADER, "files = ["]
    lines += [f"    {_quoted(name)}," for name in sorted(held)]
    lines.append("]")
    if alias:
        lines += ["", "[aliases]"]
        lines += [f"{_quoted(name)} = {_quoted(file)}" for name, file in sorted(alias.items())]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.22")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    args = parser.parse_args(argv)
    wanted = picture_candidates(Source.for_version(Version(args.version, args.sections_root)))
    files = wiki_files(Wiki(DEFAULT_API))
    held = wanted & files
    alias = aliases(wanted, files)
    path_of("bonus_pictures").write_text(render(held, alias), encoding="utf-8")
    print(f"{len(held)} of {len(wanted)} candidate pictures are on the wiki, {len(alias)} more under another name")
    for name in sorted(wanted - files - set(alias)):
        print("  missing:", name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
