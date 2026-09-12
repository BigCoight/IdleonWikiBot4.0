"""Collapse the module's two source tables into one."""

from __future__ import annotations

import pathlib

path = pathlib.Path("wiki/Module_ItemSources.lua")
text = path.read_text(encoding="utf-8")

BUILDER = """--- Every way the item is obtained, in one table.
--
-- One table rather than two. The split was `{{detdrops}}`'s: it has a Chance
-- column and nothing else, so a quest reward and a shop purchase had to go
-- somewhere separate. This draws the Type column itself, and a source that is
-- given rather than rolled for shows a dash where a rate would be.
--
-- Drops lead, because a rate is what most readers come for, and the sources an
-- editor wrote that match nothing the bot found close the table.
local function sources(dropped, rest, hand, name)
    if #dropped == 0 and #rest == 0 and #hand == 0 then return '' end
    local out = { '{{ItemDropHead|Sources for ' .. name .. '}}' }
    for _, one in ipairs(dropped) do
        out[#out + 1] = '{{ItemDropRow|' .. cell(one) .. '|' ..
            (KIND[one.Kind] or one.Kind or '') .. '|' ..
            number(one.Chance) .. '|' .. number(one.Quantity) .. '}}'
    end
    for _, one in ipairs(rest) do
        out[#out + 1] = '{{ItemDropRow|' .. cell(one) .. '|' ..
            (KIND[one.Kind] or one.Kind or '') .. '||' ..
            number(one.Quantity) .. '}}'
    end
    for _, said in ipairs(hand) do
        out[#out + 1] = '{{ItemDropRow|' .. written_cell(said) .. '|' ..
            written_kind(said) .. '||}}'
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\\n')
end

"""

start = text.index("-- The drop table, built out of the wiki's own row template.")
end = text.index("--- The same sources, joined into the one line an infobox has room for.")
text = text[:start] + BUILDER + text[end:]

OLD_TAIL = """    local parts = {}
    local spare = {}
    for _, said in ipairs(hand) do
        if not seen[said] then spare[#spare + 1] = said end
    end
    for _, part in ipairs({ drops(dropped, name), others(rest, name, spare) }) do
        if part ~= '' then parts[#parts + 1] = part end
    end
"""
NEW_TAIL = """    local spare = {}
    for _, said in ipairs(hand) do
        if not seen[said] then spare[#spare + 1] = said end
    end
"""
assert OLD_TAIL in text, "the render tail moved"
text = text.replace(OLD_TAIL, NEW_TAIL, 1)

OLD_RETURN = "                            table.concat(parts, '\\n') .. '\\n</div>')"
NEW_RETURN = "                            sources(dropped, rest, spare, name) .. '\\n</div>')"
assert OLD_RETURN in text, "the return moved"
text = text.replace(OLD_RETURN, NEW_RETURN, 1)

path.write_text(text, encoding="utf-8")
left = [one for one in ("local function drops", "local function others")
        if one in text]
print(f"one table; leftovers: {left or 'none'}")
