"""Pair each wiki animation with the one the bot cuts from the game, and check each pair.

    python animation_pairs.py <out.json>

Pairs: every NPC (``<Name>.gif`` on the wiki, the NPC export's file); every world
feature the override names a GIF for, by its key (the scenery animation of that
name, or the NPC's); the reef's fish (``Fishie<n>``, by the fish's place). Each
pair is checked against the wiki file's frame count and size: ``same frames``,
or the difference, so a pairing by name is never taken on trust.
"""

from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

from PIL import Image

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

IMAGES = Path("generated/exported/1.23/images")
FISH = {0: "Coral Fishy Yellow.gif", 1: "Coral Fishy Orange.gif", 2: "Coral Fishy Purple.gif",
        3: "Coral Fishy Green.gif", 4: "Coral Fishy Grey.gif"}


def loose(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", text.lower())


def built() -> dict[str, Path]:
    """Every cut animation, by its loose name (scenery first, NPCs after: an NPC wins a clash)."""
    found: dict[str, Path] = {}
    for one in sorted((IMAGES / "Scenery" / "Sprites").rglob("*.gif")):
        found.setdefault(loose(one.stem), one)
    for one in sorted((IMAGES / "Npc" / "Sprites").glob("*.gif")):
        found[loose(one.stem)] = one
    return found


def pairs() -> list[dict[str, str]]:
    cut, out = built(), []
    for one in sorted((IMAGES / "Npc" / "Sprites").glob("*.gif")):
        out.append({"wiki": f"{one.stem}.gif", "built": str(one), "why": "NPC, by name"})
    overrides = tomllib.loads(Path("idleonwikibot/overrides/wiki/world_feature_pictures.toml").read_text(encoding="utf-8"))
    for entry in overrides["picture"]:
        file = entry.get("file") or ""
        found = cut.get(loose(entry["feature"]))
        if file.lower().endswith(".gif") and found is not None:
            out.append({"wiki": file, "built": str(found), "why": f"{entry['area']}: feature {entry['feature']}"})
    for at, file in FISH.items():
        out.append({"wiki": file, "built": str(IMAGES / "Scenery/Sprites/Scenery3" / f"Fishie{at}.gif"),
                    "why": f"reef fish {at}"})
    seen, unique = set(), []
    for one in out:
        if (one["wiki"], one["built"]) not in seen:
            seen.add((one["wiki"], one["built"]))
            unique.append(one)
    return unique


def main(out: str) -> None:
    wiki, found = Wiki(DEFAULT_API), pairs()
    names = sorted({one["wiki"] for one in found})
    info: dict[str, dict] = {}
    for at in range(0, len(names), 50):
        got = wiki._call({"action": "query", "titles": "|".join("File:" + n for n in names[at:at + 50]),
                          "prop": "imageinfo", "iiprop": "url|size|metadata|user"})
        norm = {x["to"]: x["from"] for x in got["query"].get("normalized", [])}
        for page in got["query"]["pages"].values():
            name = norm.get(page["title"], page["title"])[5:]
            ii = (page.get("imageinfo") or [{}])[0]
            meta = {m["name"]: m["value"] for m in ii.get("metadata") or []}
            info[name] = {"missing": "missing" in page, "url": ii.get("url"), "width": ii.get("width"),
                          "height": ii.get("height"), "frames": meta.get("frameCount"), "user": ii.get("user")}
    for one in found:
        with Image.open(one["built"]) as im:
            one |= {"builtFrames": getattr(im, "n_frames", 1), "builtSize": list(im.size)}
        w = info.get(one["wiki"], {})
        one |= {"wikiFrames": w.get("frames"), "wikiSize": [w.get("width"), w.get("height")], "url": w.get("url"),
                "missing": w.get("missing", True), "uploader": w.get("user")}
        one["check"] = ("new file" if one["missing"] else
                        "same frames" if w.get("frames") == one["builtFrames"] else
                        f"frames {w.get('frames')} on the wiki, {one['builtFrames']} cut")
    Path(out).write_text(json.dumps(found, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(found), "pairs;", Counter(one["check"] if one["check"] in ("new file", "same frames") else "frames differ"
                                       for one in found))


if __name__ == "__main__":
    main(sys.argv[1])
