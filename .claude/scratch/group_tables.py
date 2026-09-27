"""Group the item table by where an item comes from, not just whether."""

from __future__ import annotations

import pathlib

path = pathlib.Path("wiki/Module_ItemTable.lua")
text = path.read_text(encoding="utf-8")

GROUPS = '''-- The tables a list is split into, in the order they are drawn. An item goes in
-- the first one it belongs to, and in `plain` if it belongs to none.
--
-- `dungeon` fills as far as the data allows: a dungeon shop is recorded, and a
-- dungeon-only item is not, because nothing in the game's tables gives one out.
-- Those fall to `none` until the bot has something to say about them.
local GROUPS = {
    { mark = 'plain',   suffix = '' },
    { mark = 'event',   suffix = ' &mdash; limited-time or event' },
    { mark = 'dungeon', suffix = ' &mdash; dungeon' },
    { mark = 'none',    suffix = ' &mdash; not obtainable' },
}

'''

anchor = "-- The game's own sentinel for a row that is not an item."
assert anchor in text
text = text.replace(anchor, GROUPS + anchor, 1)

start = text.index("    local have, lost = {}, {}")
end = text.index("    return frame:preprocess(table.concat(parts, '\\n\\n'))")
NEW = """    local kept = {}
    for _, group in ipairs(GROUPS) do kept[group.mark] = {} end
    for _, one in ipairs(got) do
        local name = one.Name or ''
        local row = {
            name = '[[' .. name .. ']]',
            image = '[[File:' .. name .. '.png|40px|link=' .. name .. ']]',
            set = sets[one.InternalName] and
                ('[[Equipment Sets#' .. sets[one.InternalName] .. '|' ..
                 sets[one.InternalName] .. ']]') or '',
            source = said[one.InternalName] or '',
        }
        for _, column in ipairs(COLUMNS) do
            if column.field then row[column.key] = one[column.field] or '' end
        end
        local put = 'plain'
        if not known[one.InternalName] then
            put = 'none'
        elseif seasonal[one.InternalName] then
            put = 'event'
        elseif dungeon[one.InternalName] then
            put = 'dungeon'
        end
        table.insert(kept[put], row)
    end

    local caption = frame.args.caption
    if caption == nil or caption == '' then caption = 'Items' end
    local parts = {}
    for _, group in ipairs(GROUPS) do
        local rows = kept[group.mark]
        if #rows > 0 then
            parts[#parts + 1] = draw(rows, filled(rows, asked),
                                     caption .. group.suffix)
        end
    end
"""
text = text[:start] + NEW + text[end:]
text = text.replace("    local said, known = Sources.bulk(asking)",
                    "    local said, known, seasonal, dungeon = Sources.bulk(asking)", 1)

path.write_text(text, encoding="utf-8")
print("grouped:", [one for one in ("GROUPS", "seasonal", "dungeon") if one in text])
