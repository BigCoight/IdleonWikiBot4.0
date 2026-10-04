-- Draws the Atom Collider's atoms from the data IdleonWikiBot publishes.
--
-- The data lives at Module:AtomCollider/data.json and is written by the bot
-- from the game's own lists and rules. Do not edit that page: the next run
-- replaces it. This module is safe to edit -- it is presentation. The wiki's
-- own facts live on Data:Atom Collider Notes (see Template:TableNote).
--
-- p.atoms   every atom: picture, name, bonus per level and the atoms its levels
--           cost to the cap; the atoms open from the start, then a row naming
--           what opens the rest, in order

local data = mw.loadJsonData('Module:AtomCollider/data.json')
local T = require('Module:GameTable')

local p = {}

local NOTES = 'Data:Atom Collider Notes'

-- Where each opening source's feature is explained.
local LINKS = { Compass = 'Wind Walker#Compass' }

-- The game's text as the table shows it: { is the bonus per level and < the
-- atom's level (1 per level); a "Total bonus" sentence reports the player's
-- own total and is left out.
local function text(one)
    local said = one.text:gsub('%s*Total bonus:.*$', '')
    said = said:gsub('<', '~')
    return T.text(said, { ['{'] = T.perLevel(one.perLevel), ['~'] = T.perLevel(1) })
end

local function opens()
    local named = {}
    for _, one in ipairs(data.opens) do
        local link = '[[' .. (LINKS[one.feature] and (LINKS[one.feature] .. '|' .. one.feature) or one.feature) .. ']]'
        named[#named + 1] = one.name and (link .. ' (' .. one.name .. ')') or link
    end
    return "! colspan=\"4\" style=\"text-align:center\" | The atoms below open one at a time, in this order, one for each of: " ..
        mw.text.listToText(named)
end

function p.atoms(frame)
    local notes = T.notes(NOTES)
    local rows = {}
    for at, one in ipairs(data.atoms) do
        if at == data.available + 1 then rows[#rows + 1] = { raw = opens() } end
        local note = notes.get('atoms', one.name) or {}
        -- A table under the text must start a line of its own.
        local after = ''
        if note.after and note.after ~= '' then
            after = (note.after:sub(1, 1) == '{' and '\n' or '<br>') .. note.after
        end
        rows[#rows + 1] = { key = one.name, maxLevel = data.maxLevel, cells = {
            image = '[[File:' .. (note.file or (one.name .. '.png')) .. '|link=]]',
            name = one.name,
            effect = text(one) .. after,
            -- Typed a level, the atoms it costs: the bot's formula, before reductions.
            cost = one.costFormula and T.costs({ formula = one.costFormula, max = data.maxLevel,
                unit = 'x Atoms', note = 'Before reductions.',
                today = '{{Icons|Atoms}} ' .. T.amount(one.totalCost) })
                or '{{Icons|Atoms}} ' .. T.amount(one.totalCost),
        } }
    end
    return T.draw(frame, { name = 'atoms', notes = notes, class = 'wikitable Building', rows = rows, columns = {
        { id = 'image', head = 'Atom Image' }, { id = 'name', head = 'Name' }, { id = 'effect', head = 'Effect' },
        { id = 'cost', head = "style='width: 230px;'|Atoms to Lvl " .. string.format('%d', data.maxLevel) } } })
end

return p
