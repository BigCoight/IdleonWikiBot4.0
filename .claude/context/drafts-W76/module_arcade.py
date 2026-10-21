"""Module:Arcade on its live text: the levels past the gold balls, and each card's bonus at the shop's top.

Each replacement asserts its target occurs once. Prints the patched text's path; saves nothing.
"""

import sys
from pathlib import Path

live = Path(sys.argv[1]).read_text(encoding="utf-8")
out = Path(sys.argv[2])

REPLACEMENTS = [
    (
        "-- p.odds   each reward's chance per ball launched, from the ball's motion\n",
        "-- p.odds   each reward's chance per ball launched, from the ball's motion\n"
        "-- p.beyond the levels past the gold balls, the same for every bonus: each level,\n"
        "--          its price and currency, and what a bonus is multiplied by there.\n",
    ),
    (
        "-- The bonus at level 100 in its unit: an amount, a percentage, or a multiplier\n"
        "-- (the game's `}x`, one plus the value in hundredths).\n"
        "local function mostBonus(row)\n"
        "    local value = tonumber(row.maxBonus) or 0\n",
        "-- The bonus at the shop's top level (`topLevel`, past the gold balls) in its\n"
        "-- unit: an amount, a percentage, or a multiplier (the game's `}x`, one plus the\n"
        "-- value in hundredths). Data from before the top was published gives the bonus\n"
        "-- at the last gold ball level.\n"
        "local function mostBonus(row)\n"
        "    local value = tonumber(row.topBonus or row.maxBonus) or 0\n",
    ),
    (
        "                -- No max level on a card: it is 100 for every bonus in the\n"
        "                -- shop. `MaxLevel` is in Cargo for a page that wants to state\n"
        "                -- it once.\n",
        "                -- No max level on a card: it is the same for every bonus in\n"
        "                -- the shop, and p.beyond states the levels past the gold balls.\n",
    ),
    (
        "-- A bucket's amount as the panel writes it:",
        "-- The levels past the gold balls: the price of reaching each, in its own\n"
        "-- currency, and what a bonus is multiplied by there. The cards' Cost to Max\n"
        "-- is the gold balls alone.\n"
        "function p.beyond(frame)\n"
        "    local rows = {}\n"
        "    local first\n"
        "    for _, one in ipairs(T.rows('Arcade', 'beyond')) do\n"
        "        first = first or one.level\n"
        "        rows[#rows + 1] = { key = tostring(one.level), cells = {\n"
        "            level = T.amount(one.level),\n"
        "            price = T.amount(one.price) .. 'x ' .. tostring(one.currency),\n"
        "            bonus = T.amount(one.multiplier) .. 'x',\n"
        "        } }\n"
        "    end\n"
        "    if first == nil then return '' end\n"
        "    local caption = frame.args.caption\n"
        "    if caption == nil or caption == '' then caption = 'Beyond Level ' .. tostring(first - 1) end\n"
        "    return T.draw(frame, { name = 'beyond', form = 'table', caption = caption, rows = rows,\n"
        "        columns = { { id = 'level', head = 'Level' }, { id = 'price', head = 'Price' },\n"
        "            { id = 'bonus', head = 'Bonus' } } })\n"
        "end\n\n"
        "-- A bucket's amount as the panel writes it:",
    ),
]

text = live
for old, new in REPLACEMENTS:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"expected one {old[:60]!r}, found {count}")
    text = text.replace(old, new, 1)
out.write_text(text, encoding="utf-8")
print(out)
