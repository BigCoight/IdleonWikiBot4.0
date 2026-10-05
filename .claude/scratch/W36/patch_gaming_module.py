"""Apply the Fertilizer table, the Seashell box and the bit display to wiki/Module_Gaming.lua.

Each replacement must match exactly once. The Lua blocks are files in `lua/`.

    python .claude/scratch/W36/patch_gaming_module.py
"""

from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent
MODULE = HERE.parents[2] / "wiki" / "Module_Gaming.lua"

HEADER_OLD = """-- p.shellRanks the plant evolutions each Elegant Seashell rank needs
"""
HEADER_NEW = """-- p.shellRanks the plant evolutions each Elegant Seashell rank needs, and a
--              box for any rank past the table
-- p.fertilizer the three Fertilizer upgrades: effect and cost at any level
"""
BOARDS_OLD = """-- Both are boards (Module:GameTable's p.cards): the game's shape on every
-- screen, full text on a wide one, numbered tiles and a key on a phone.
"""
BOARDS_NEW = """-- Superbits and Palette are boards (Module:GameTable's p.cards): the game's
-- shape on every screen, full text on a wide one, numbered tiles and a key on a
-- phone. Every amount of bits is written by Module:BitDisplay, as the game
-- writes it.
"""
REQUIRE_OLD = "local PerLevel = require('Module:PerLevel')\n"
REQUIRE_NEW = REQUIRE_OLD + "local BitDisplay = require('Module:BitDisplay')\n"
COST_OLD = """-- A cost in full, as {{Bitsdisplay}} takes it: no exponent notation.
local function cost(value)
    return '{{Bitsdisplay|' .. string.format('%.0f', value) .. '}}'
end
"""
COST_NEW = """-- A cost in bits, as the game writes it.
local function cost(value)
    return BitDisplay.amount(value)
end
"""
SHELL_OLD = """        rows[#rows + 1] = { key = string.format('%d', picture), cells = {
            rank = '[[File:Elegant Seashell Tier ' .. string.format('%d', picture + 1) .. ".png|link=]]<br>'''" .. label .. "'''",
            need = (#ranks > 1 and '\\n' or '') .. table.concat(lines, '\\n'),
        } }
"""
BOG_AT = "function p.bogLog(frame)\n"


def main() -> None:
    text = MODULE.read_text(encoding="utf-8")
    pairs = [
        (HEADER_OLD, HEADER_NEW), (BOARDS_OLD, BOARDS_NEW), (REQUIRE_OLD, REQUIRE_NEW), (COST_OLD, COST_NEW),
        (SHELL_OLD, (HERE / "lua" / "shell_box.lua").read_text(encoding="utf-8")),
        (BOG_AT, (HERE / "lua" / "fertilizer.lua").read_text(encoding="utf-8") + BOG_AT),
    ]
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit(f"{text.count(old)} matches for {old[:60]!r}")
        text = text.replace(old, new)
    MODULE.write_text(text, encoding="utf-8", newline="\n")
    print(f"{MODULE}: {len(pairs)} replacements")


if __name__ == "__main__":
    main()
