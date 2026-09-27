"""Fourth pass: the arcade, autolink, chance and number modules."""

from __future__ import annotations

import pathlib

FIX = {
    "wiki/Module_Arcade.lua": [
        (
            "-- Not {{Numdisplay}}, which writes 285 K above a hundred thousand. That is the\n"
            "-- right thing for a bonus you are reading past and the wrong thing for a price\n"
            "-- you are saving up for, and the hand-written table gave the exact figure.\n",
            "-- Not {{Numdisplay}}, which writes 285 K above a hundred thousand. A price is\n"
            "-- given exactly.\n",
        ),
        (
            "-- Drawn here rather than by a Cargo query for two reasons, and either alone\n"
            "-- would be enough. A query returns rows in the TABLE's order, and a rotation is\n"
            "-- given in the game's own order -- so the ids have to be put back the way they\n"
            "-- were asked for. And a query fills a table's rows one after another and cannot\n"
            "-- wrap them every third, which is what makes this a grid rather than a list.\n"
            "--\n"
            "-- Everything shown is the bonus at full: there is no save behind a wiki page,\n"
            "-- so the level you are on and what your next level costs are not facts this can\n"
            "-- state. What it can state is where the bonus tops out and what getting there\n"
            "-- costs.\n",
            "-- Drawn here rather than by a Cargo query: a query returns rows in the table's\n"
            "-- order and a rotation is given in the game's, and a query cannot wrap its rows\n"
            "-- every third, which is what makes this a grid.\n"
            "--\n"
            "-- Everything shown is the bonus at full. A wiki page has no save behind it, so\n"
            "-- the level a reader is on is not a fact this can state.\n",
        ),
        (
            "    -- A collapsed table needs a caption, or only part of it collapses.\n"
            "    -- `jquery.makeCollapsible` puts the toggle in the caption when there is\n"
            "    -- one and folds every row away; with no caption it puts the toggle in the\n"
            "    -- first row and leaves that row showing, which here is the first three\n"
            "    -- cards. So one is supplied rather than left to the caller.\n",
            "    -- A collapsed table needs a caption, so one is always supplied.\n"
            "    -- `jquery.makeCollapsible` puts the toggle in the caption and folds every\n"
            "    -- row away; with no caption the toggle goes in the first row, which stays\n"
            "    -- showing.\n",
        ),
        (
            "            -- Named but not in the table. Said rather than skipped: a silently\n"
            "            -- shorter grid looks like a rotation with fewer bonuses in it.\n",
            "            -- Named but not in the table. Drawn as a gap rather than skipped,\n"
            "            -- so the grid is not silently short.\n",
        ),
        (
            "                -- No max level on a card: it is 100 for every bonus in the\n"
            "                -- shop, so saying it nine times a rotation is nine times the\n"
            "                -- same sentence. `MaxLevel` stays in Cargo for a page that\n"
            "                -- wants to state it once.\n",
            "                -- No max level on a card: it is 100 for every bonus in the\n"
            "                -- shop. `MaxLevel` is in Cargo for a page that wants to state\n"
            "                -- it once.\n",
        ),
        (
            "-- Which nine are on offer is the one thing here a person still has to say. A\n"
            "-- rotation is an event with no date in the game's files, so `purchasable` is\n"
            "-- hand-set -- one line per rotation, against the sixty-odd rows it used to be.\n",
            "-- Which nine are on offer is hand-set in `purchasable`: a rotation is an event\n"
            "-- with no date in the game's files.\n",
        ),
    ],
    "wiki/Module_Autolink.lua": [
        (
            "--   * The FIRST occurrence in a sentence, once. Linking the same word four\n"
            "--     times in one cell is what the style guide tells people not to do by hand.\n"
            "--   * Never inside an existing [[link]], and a term somebody has linked by hand\n"
            "--     counts as already done wherever it sits -- their link is the one that\n"
            "--     stands.\n",
            "--   * The FIRST occurrence in a sentence, once.\n"
            "--   * Never inside an existing [[link]]. A term already linked by hand counts\n"
            "--     as done wherever it sits, and that link is the one that stands.\n",
        ),
        (
            "-- A term inside a link somebody already wrote counts as done. Without this, a\n"
            "-- sentence that links Farming by hand and says Farming again gets a second\n"
            "-- link, which is what 'first occurrence only' exists to stop -- and the\n"
            "-- hand-written one is the one that should stand.\n",
            "-- A term inside an existing link counts as done, so a sentence that links\n"
            "-- Farming by hand and says it again does not get a second link.\n",
        ),
    ],
    "wiki/Module_Chancedisplay.lua": [
        (
            "-- **The formatting is not done here.** Module:NumberFormater carries the\n"
            "-- game's own rules, read off its bundle, and this calls into them: three\n"
            "-- significant figures, the K/M/B/T/Q/QQ ladder, and an exponent below 0.001.\n"
            "-- This module used to keep its own copies of significant figures, thousands\n"
            "-- separators and a tiny-value cutoff; three copies of one rule is three places\n"
            "-- for it to drift.\n",
            "-- The formatting is Module:NumberFormater's, which carries the game's own\n"
            "-- rules: three significant figures, the K/M/B/T/Q/QQ ladder, and an exponent\n"
            "-- below 0.001.\n",
        ),
    ],
    "wiki/Module_NumberFormater.lua": [
        (
            "-- **This rule is the wiki's, and it is here because the game has none.** Its\n"
            "-- finest mode stops at three decimals, so 0.004 is the smallest number it can\n"
            "-- write: 0.0004 and everything below it comes out of the game as `0`. A page\n"
            "-- saying a bonus is `0` when it is not is worse than a page saying `0.0004`.\n"
            "--\n"
            "-- Three figures rather than some other count because that is what the suffix\n"
            "-- ladder gives at the other end -- `1.24 M`, `124 M` -- so one rule now covers\n"
            "-- the whole range instead of two that meet in the middle.\n",
            "-- The wiki's rule, the game having none: its finest mode stops at three\n"
            "-- decimals, so anything below 0.004 comes out of the game as `0`. Three figures\n"
            "-- is what the suffix ladder gives at the other end -- `1.24 M`, `124 M` -- so\n"
            "-- one rule covers the whole range.\n",
        ),
        (
            "    -- Only above 1. A small one is never read as digits: it is not equal to\n"
            "    -- its own floor, so it goes to `significant`, which works from the value.\n"
            "    -- Writing it out instead would need a fixed number of decimals, and any\n"
            "    -- number chosen is a cliff -- 20 of them turns 1e-21 into zero.\n",
            "    -- Only above 1. A small number is not equal to its own floor, so it goes\n"
            "    -- to `significant`, which works from the value rather than the digits.\n",
        ),
        (
            "        -- Tested on the VALUE, not on whether the text holds a point. Lua\n"
            "        -- writes a small float as `2e-06`, which has no point in it and whose\n"
            "        -- digits read as 206 -- so a millionth came out as two hundred and six.\n"
            "        -- A fraction, and no mode asked for. The game floors here and the\n"
            "        -- value disappears, so it is written to three significant figures\n"
            "        -- instead -- see `significant`, which is the wiki's rule and not the\n"
            "        -- game's. A big whole number never reaches here: it equals its own\n"
            "        -- floor, so it goes on to the digit-string path that keeps it exact.\n",
            "        -- Tested on the VALUE, not on whether the text holds a point: Lua\n"
            "        -- writes a small float as `2e-06`, which has no point and whose digits\n"
            "        -- read as 206.\n"
            "        --\n"
            "        -- A fraction with no mode asked for. The game floors here and the value\n"
            "        -- disappears, so it is written to three significant figures instead --\n"
            "        -- see `significant`. A big whole number equals its own floor and goes\n"
            "        -- on to the digit-string path, which keeps it exact.\n",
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
