"""Pair each wiki animation with the one the bot cuts from the game, by fit, and check each pair.

    python animation_pairs.py <out.json>

Pairs: every NPC (``<Name>.gif`` on the wiki, the NPC export's file); every world
feature the override names a GIF for, by its key (the scenery animation of that
name, or the NPC's); the reef's fish (``Fishie<n>``, by the fish's place). Each
pair is then fitted: the cut with the wiki file's frame count and size (each cell
at two pixels to one) is the match, the name-alike one where several fit;
``fits`` where the paired cut is it, ``fits, wiki cropped`` where it has the same frames
and the wiki's file is the cell cropped smaller, ``refit`` where another cut fits better, and
``no fit`` where none does (a GIF the wiki assembled from several animations, or
with motion the game's code adds), so a pairing by name is never taken on trust.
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
    shapes: dict[Path, tuple[int, tuple[int, int]]] = {}
    for one in [*(IMAGES / "Scenery" / "Sprites").rglob("*.gif"), *(IMAGES / "Npc" / "Sprites").glob("*.gif")]:
        with Image.open(one) as im:
            shapes[one] = (getattr(im, "n_frames", 1), im.size)

    def fitting(frames: int, size: tuple[int, int]) -> list[Path]:
        return [path for path, (n, (w, h)) in shapes.items()
                if n == frames and abs(w - size[0]) <= 2 and abs(h - size[1]) <= 2]

    for one in found:
        frames, size = shapes[Path(one["built"])]
        w = info.get(one["wiki"], {})
        one |= {"builtFrames": frames, "builtSize": list(size), "wikiFrames": w.get("frames"),
                "wikiSize": [w.get("width"), w.get("height")], "url": w.get("url"),
                "missing": w.get("missing", True), "uploader": w.get("user")}
        if one["missing"]:
            one["check"] = "new file"
            continue
        fits = fitting(int(w.get("frames") or 0), (int(w.get("width") or 0), int(w.get("height") or 0)))
        if Path(one["built"]) in fits:
            one["check"] = "fits"
        elif fits:
            named = [path for path in fits if loose(path.stem)[:5] in loose(one["wiki"]) or
                     loose(one["wiki"].rsplit(".", 1)[0])[:5] in loose(path.stem)]
            choice = (named or fits)[0] if len(named) == 1 or len(fits) == 1 else None
            if choice is None:
                one["check"] = "several fit: " + ", ".join(path.stem for path in fits[:4])
            else:
                one |= {"check": "refit", "was": one["built"], "built": str(choice)}
                one["builtFrames"], one["builtSize"] = shapes[choice][0], list(shapes[choice][1])
        elif (w.get("frames") == frames and int(w.get("width") or 0) <= size[0] + 2
              and int(w.get("height") or 0) <= size[1] + 2):
            # The same animation by name and frames, cropped smaller on the wiki.
            one["check"] = "fits, wiki cropped"
        else:
            one["check"] = "no fit"
    Path(out).write_text(json.dumps(found, indent=1), encoding="utf-8")
    from collections import Counter
    print(len(found), "pairs;", Counter(one["check"].split(":")[0] for one in found))


if __name__ == "__main__":
    main(sys.argv[1])
