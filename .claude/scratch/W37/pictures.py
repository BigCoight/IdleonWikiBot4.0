"""Every named talent's picture against the wiki: present, same bytes, or held under another name.

For each talent the game names, the game's picture (``UISkillIcon<id>.png`` in
the 1.22 image export) is hashed and compared with ``File:<name>.png``; a
missing or different file is looked up by SHA-1 (``list=allimages&aisha1=``).
Reads only.

    python .claude/scratch/W37/pictures.py
"""

from __future__ import annotations

import collections
import hashlib
import json
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.talent import talent_rows
from idleonwikibot.repos.version import Version

MAIN = Path(r"C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0")
EXPORT = MAIN / "generated" / "exported" / "1.22" / "images"


def main() -> int:
    rows = talent_rows(Source.for_version(Version("1.22", MAIN / "generated" / "sections")))
    written = json.loads((EXPORT / "_index.json").read_text(encoding="utf-8"))["written"]
    w = Wiki(DEFAULT_API)
    names = sorted({r["name"] for r in rows if r["name"]})
    game: dict[str, set[str]] = collections.defaultdict(set)
    for r in rows:
        rel = written.get(f"assets/data/UISkillIcon{r['id']}.png")
        if r["name"] and rel:
            game[r["name"]].add(hashlib.sha1((EXPORT / rel).read_bytes()).hexdigest())
    wiki: dict[str, str | None] = {}
    for at in range(0, len(names), 50):
        got = w._call({"action": "query", "prop": "imageinfo", "iiprop": "sha1",
                       "titles": "|".join(f"File:{n}.png" for n in names[at:at + 50])})
        norm = {x["to"]: x["from"] for x in got["query"].get("normalized", [])}
        for page in got["query"]["pages"].values():
            title = norm.get(page["title"], page["title"])
            info = page.get("imageinfo")
            wiki[title[5:-4]] = info[0]["sha1"] if info else None
    counts: collections.Counter[str] = collections.Counter()
    report = []
    for n in names:
        shas = game.get(n, set())
        if wiki.get(n) is not None and wiki[n] in shas:
            counts["same bytes"] += 1
            continue
        held = []
        for sha in shas:
            got = w._call({"action": "query", "list": "allimages", "aisha1": sha, "ailimit": "10"})
            held += [i["name"] for i in got["query"]["allimages"]]
        kind = ("present, other bytes" if wiki.get(n) else "missing") + (", held as another" if held else "")
        counts[kind] += 1
        report.append((n, kind, sorted(set(held)), len(shas)))
    print(dict(counts), "of", len(names))
    for one in report:
        print(one)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
