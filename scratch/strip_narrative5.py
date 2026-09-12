"""Fifth pass: the spelunking module."""

from __future__ import annotations

import pathlib

FIX = {
    "wiki/Module_Spelunking.lua": [
        (
            "-- `#data.rocks` is 0 here, not 115. mw.loadJsonData hands back a read-only\n"
            "-- proxy table, and the length operator is not implemented on it -- `ipairs`\n"
            "-- walks it correctly, so the two disagree and only the count is wrong. Counted\n"
            "-- by walking for that reason.\n",
            "-- Counted by walking. `mw.loadJsonData` hands back a read-only proxy, on which\n"
            "-- the length operator is not implemented and returns 0; `ipairs` walks it\n"
            "-- correctly.\n",
        ),
        (
            "        -- `@` last: the game writes a space either side of it, and the two left\n"
            "        -- behind collapse into one when the page is drawn. No elixir carries\n"
            "        -- any of the other marks today, so `?` never appears here; it is the\n"
            "        -- same placeholder the shop uses, so that one added by a patch does not\n"
            "        -- read differently three tables apart.\n",
            "        -- `@` last: the game writes a space either side of it, and the two left\n"
            "        -- behind collapse into one when the page is drawn. Any other mark\n"
            "        -- becomes `?`, the same placeholder the shop uses.\n",
        ),
        (
            "-- The files are uploaded at twice the game's size, so left to itself one draws\n"
            "-- 60 pixels wide and towers over the sentence it sits in. Held to a height\n"
            "-- rather than a width: the five tiers are 27 pixels tall and between 27 and 30\n"
            "-- wide, so a width would leave them at four different heights on one line.\n",
            "-- The files are uploaded at twice the game's size, so a size is given. Held to\n"
            "-- a height rather than a width: the five tiers are one height and four widths,\n"
            "-- and a width would leave them uneven on one line.\n",
        ),
        (
            "-- Counted in digits rather than divided. The far corner of the shop costs more\n"
            "-- than 1e38 and Lua's number is a float, so dividing would round the answer\n"
            "-- before it reached the page. Every denominator is a power of ten, so dropping\n"
            "-- that many digits off the end IS the division, and it is exact.\n",
            "-- Counted in digits rather than divided: the shop's prices pass 1e38 and Lua's\n"
            "-- number is a float. Every denominator is a power of ten, so dropping that many\n"
            "-- digits off the end is the division, exactly.\n",
        ),
        (
            "        -- `Description` is the fallback, and it is the raw sentence: a wiki\n"
            "        -- whose store has not been re-run since `Filled` was declared has an\n"
            "        -- empty column, and printing the game's marks at a reader is worse than\n"
            "        -- printing `?`. **The placeholder is not `x`** -- the game writes `x`\n"
            "        -- after a multiplier itself, and `x` here printed \"xx more amber\".\n",
            "        -- `Description` is the fallback and is the raw sentence, for a wiki\n"
            "        -- whose store has not been re-run since `Filled` was declared. Its\n"
            "        -- marks become `?` rather than `x`: the game writes `x` after a\n"
            "        -- multiplier itself.\n",
        ),
        (
            "-- **Dropping the mark is not an option.** That is what this did before Form\n"
            "-- reached the table, and the cell read \"x Total Spelunking POW\": a finished\n"
            "-- sentence missing its number, which reads as if there were none.\n",
            "-- The mark is never simply dropped: \"x Total Spelunking POW\" is a finished\n"
            "-- sentence missing its number, which reads as if there were none.\n",
        ),
    ],
}

for path, pairs in FIX.items():
    f = pathlib.Path(path)
    t = f.read_text(encoding="utf-8")
    for old, new in pairs:
        if old in t:
            t = t.replace(old, new, 1)
        else:
            print("  MISS", path, old.splitlines()[0][:60])
    f.write_text(t, encoding="utf-8")
    print("done", path)
