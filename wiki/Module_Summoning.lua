-- Draws Summoning's tables from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Summoning/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts live on
-- Data:Summoning Notes (see Template:TableNote).
--
-- p.upgrades   one essence colour's upgrades (colour=White ... Teal): picture,
--              name, bonus, cost, highest level

local data = mw.loadJsonData('Module:Summoning/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Summoning Notes')
    return notes
end

-- The essence colours in the game's order (the upgrade's colour, from 0), with
-- the letter the wiki's upgrade pictures use.
local COLOURS = {
    { name = 'White', letter = 'W' }, { name = 'Green', letter = 'G' }, { name = 'Yellow', letter = 'Y' },
    { name = 'Blue', letter = 'B' }, { name = 'Purple', letter = 'P' }, { name = 'Red', letter = 'R' },
    { name = 'Cyan', letter = 'C' }, { name = 'Teal', letter = 'T' },
}

-- The game's text without the lines that report the player's running total
-- ("Total bonus: +}%", "Cost resets in"): the wiki has no save to fill them from.
local function unsaved(text)
    local kept = {}
    for line in mw.text.gsplit(text, '@', true) do
        local trimmed = mw.text.trim(line)
        if not (trimmed:find('^Total [Bb]onus') or trimmed:find('^Cost resets in')) then
            kept[#kept + 1] = line
        end
    end
    return table.concat(kept, '@')
end

function p.upgrades(frame)
    local wanted = frame.args.colour
    local colour
    for at, one in ipairs(COLOURS) do
        if one.name == wanted then colour = at - 1 end
    end
    if colour == nil then
        return '<span class="error">Module:Summoning: colour=' .. mw.text.nowiki(tostring(wanted)) ..
            ' is not an essence colour</span>'
    end
    local shown = COLOURS[colour + 1]
    local essence = '[[File:Summoning_Essence_' .. shown.name .. '.png|link=]]'
    local rows, count = {}, 0
    for _, one in ipairs(data.upgrades) do
        if one.colour == colour then
            count = count + 1
            rows[#rows + 1] = { key = one.name, cells = {
                image = '[[File:Summoning_Upgrade_' .. shown.letter .. ' ' .. count .. '.png|link=]]',
                name = one.name,
                description = T.text(unsaved(one.text), { ['{'] = T.perLevel(one.perLevel) }),
                -- An upgrade with one level is bought once: its increment is never used.
                cost = "'''Base Cost:''' " .. T.amount(one.cost) .. (one.maxLevel == 1 and '' or
                    ("<br>'''Increment:''' " .. string.format('%.10g', one.costExponent) .. 'x')),
                max = one.maxLevel and T.amount(one.maxLevel) or '&mdash;',
            } }
        end
    end
    return T.draw(frame, { name = mw.ustring.lower(shown.name), notes = reader(),
        class = 'wikitable mw-collapsible mw-collapsed', caption = essence .. ' ' .. shown.name .. ' Essence Upgrades',
        columns = { { id = 'image', head = 'Image' }, { id = 'name', head = 'Name' },
            { id = 'description', head = 'Description' }, { id = 'cost', head = essence .. ' Cost' },
            { id = 'max', head = 'Max Lvl' } }, rows = rows })
end

return p
