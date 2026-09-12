"""Third pass: the storing modules and the last bolded claim."""

from __future__ import annotations

import pathlib

FIX: dict[str, list[tuple[str, str]]] = {
    "wiki/Module_Item.lua": [
        (
            "-- `from` and `to` count from 1 and are inclusive. **The storing is split across\n"
            "-- several Data: pages and the data page is not** -- one JSON page stays the\n"
            "-- truth, and only the calling is divided.\n"
            "--\n"
            "-- It has to be. MediaWiki's preprocessor builds the whole expansion in PHP\n"
            "-- memory, and 2,461 calls of 32 parameters exhausts the 128 MB limit outright:\n"
            "-- a fatal error, not a slow page. Measured on this wiki -- 1,000 rows expand in\n"
            "-- 1.9 seconds, 1,500 rows die. 800 leaves room for the game to grow without\n"
            "-- anybody having to notice.\n",
            "-- `from` and `to` count from 1 and are inclusive. The calling is split across\n"
            "-- several Data: pages; the JSON page holding the data is not. MediaWiki's\n"
            "-- preprocessor builds the whole expansion in PHP memory and dies outright at\n"
            "-- the 128 MB limit, so a slice is 800 rows.\n",
        ),
    ],
    "wiki/Module_ItemSource.lua": [
        (
            "-- `from` and `to` count from 1 and are inclusive. **The storing is split across\n"
            "-- several Data: pages and the data page is not** -- one JSON page stays the\n"
            "-- truth, and only the calling is divided.\n"
            "--\n"
            "-- It has to be. MediaWiki's preprocessor builds the whole expansion in PHP\n"
            "-- memory and dies outright when it runs out -- a fatal error, not a slow page.\n"
            "-- The slice size is measured against this template rather than guessed: see\n"
            "-- Data:ItemSource 1 for what it came to.\n",
            "-- `from` and `to` count from 1 and are inclusive. The calling is split across\n"
            "-- several Data: pages; the JSON page holding the data is not. MediaWiki's\n"
            "-- preprocessor builds the whole expansion in PHP memory and dies outright when\n"
            "-- it runs out, so the slice size is set against this template: see\n"
            "-- Data:ItemSource 1.\n",
        ),
    ],
    "wiki/Module_ItemUsedIn.lua": [
        (
            "-- Kinds whose stored quantity is a **base cost that grows with the level**, not\n"
            "-- the cost. Publishing the base as though it were the price is the one way this\n"
            "-- column can mislead: a bubble wants more of an item at every level, and `10`\n"
            "-- reads as the whole of it.\n"
            "--\n"
            "-- The number stays in `ItemUses.Quantity`; this is the reading of it.\n",
            "-- Kinds whose stored quantity is a base cost that grows with the level, not the\n"
            "-- cost. A bubble wants more of an item at every level, so the base read as a\n"
            "-- price is wrong. The number stays in `ItemUses.Quantity`.\n",
        ),
    ],
}

for path, pairs in FIX.items():
    file = pathlib.Path(path)
    text = file.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in text:
            text = text.replace(old, new, 1)
        else:
            print(f"  MISS {path}: {old.splitlines()[0][:70]}")
    file.write_text(text, encoding="utf-8")
    print(f"{path}: done")
