local p = {}

local Box = require('Module:ItemBox')
local T = require('Module:GameTable')

-- One equipment set, as {{SetTable}} draws it: a {{Toggle}} headed by the set,
-- its members in the game's three groups, and its effect.

-- The groups, in the order the game lists them.
local GROUPS = {
    { slot = 'Armour', label = 'Armour' },
    { slot = 'Weapon', label = 'Weapons' },
    { slot = 'Tool',   label = 'Tools' },
}

-- How the requirement under a group is worded.
local COUNT = { 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight' }

local function note(text)
    return '<div style="font-size: smaller; font-style: italic; text-align: center;">' ..
        text .. '</div>'
end

--- What a group asks for. Every armour piece is required; of the tools and
--- the weapons, only the number the set names.
local function asked(slot, first, count)
    if slot == 'Armour' then return note('All of these') end
    local need = tonumber(slot == 'Tool' and first.ToolsNeeded or first.WeaponsNeeded) or 0
    if need <= 0 or count == 0 then return '' end
    if need >= count then return note('All of these') end
    return note((COUNT[need] or tostring(need)) .. ' of these')
end

--- The set.
--
-- @param set the set's name, as `ItemSets.SetName` spells it
-- @param image the item whose icon heads the block; the set's first armour
--        piece if not given
-- @param collapsed anything non-empty starts the block folded
function p.render(frame)
    local name = mw.text.trim(frame.args.set or '')
    if name == '' then return "'''{{SetTable}} needs a set.'''" end

    -- `_ID` is the order the rows were stored in, which is the game's order
    -- within each group.
    local rows = mw.ext.cargo.query('ItemSets,ItemData',
        'ItemData.Name=Name,ItemSets.Slot=Slot,ItemSets.ToolsNeeded=ToolsNeeded,' ..
        'ItemSets.WeaponsNeeded=WeaponsNeeded,ItemSets.Bonus=Bonus,ItemSets.Effect=Effect',
        {
            join = 'ItemSets.Item=ItemData.InternalName',
            where = 'ItemSets.SetName="' .. name .. '"',
            orderBy = 'ItemSets._ID',
            limit = '100',
        })
    if #rows == 0 then return "''No set called " .. name .. ".''" end

    local by = {}
    for _, group in ipairs(GROUPS) do by[group.slot] = {} end
    for _, row in ipairs(rows) do
        if by[row.Slot] then table.insert(by[row.Slot], row) end
    end

    local image = mw.text.trim(frame.args.image or '')
    if image == '' then
        local first = by.Armour[1] or rows[1]
        image = first.Name or ''
    end

    local columns, cells = {}, {}
    for _, group in ipairs(GROUPS) do
        columns[#columns + 1] = { id = group.slot, head = group.label }
        local members = by[group.slot]
        local names = {}
        for _, one in ipairs(members) do
            names[#names + 1] = '{{ItemDisplay|' .. (one.Name or '') .. '}}'
        end
        cells[group.slot] = #members > 0 and
            (asked(group.slot, rows[1], #members) .. table.concat(names, '<br>')) or '&mdash;'
    end
    -- One row of the set's members, then its effect across the three columns:
    -- it stays a table.
    local drawn = T.draw(frame, { name = 'set', form = 'table', class = 'wikitable wikitablecellborders',
        columns = columns, rows = {
            { key = name, cells = cells, line = " style='vertical-align: top;'" },
            { raw = "!colspan=\"3\" style='text-align: center;'|Set Effect" },
            { raw = "|colspan=\"3\" style='text-align: center; font-size: 24px'|" ..
                Box.filled(rows[1].Effect, rows[1].Bonus) },
        } })
    return frame:preprocess('{{Toggle|image=' .. image .. '|title=' .. name ..
        ((frame.args.collapsed or '') ~= '' and '|collapsed=y' or '') .. '}}\n' .. drawn .. '\n</div></div>')
end

return p
