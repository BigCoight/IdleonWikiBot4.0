-- Draws Mr Minehead's Depth Charge upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Minehead/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts, the
-- Research level each upgrade needs among them, live on Data:Minehead Notes
-- (see Template:TableNote).
--
-- p.upgrades   every upgrade: picture, name, most levels, effect, Research level
-- p.opponents  every opponent in the fight order: picture, introduction, bonus,
--              hit points, a new account's depth charges; under it, what lowers them

local data = mw.loadJsonData('Module:Minehead/data.json')
local T = require('Module:GameTable')

local p = {}

-- The screen's $ where it is the upgrade's own level: El' Cheapo Upgrado's
-- discount is 100 x (1 - 1 / (1 + level x amount / 100)). The others are the
-- screen's own tables or the player's figures, on Data:Minehead Notes.
local DOLLAR = {
    [26] = function(one)
        return "'''{100 × (1 − 1 ÷ (1 + " .. string.format('%.10g', one.perLevel) .. " × level ÷ 100))}'''"
    end,
}

function p.upgrades(frame)
    local notes = T.notes('Data:Minehead Notes')
    local rows = {}
    for at, one in ipairs(data.upgrades) do
        rows[#rows + 1] = { key = one.name, cells = {
            image = '[[File:Minehead Upgrade ' .. at .. '.png|link=]]',
            name = one.name,
            max = T.amount(one.maxLevel),
            -- { is the bonus, } the bonus as a multiplier.
            effect = T.text(one.text, { ['{'] = T.perLevel(one.perLevel),
                ['}'] = '(1 + ' .. T.perLevel(one.perLevel / 100) .. ')', ['$'] = DOLLAR[at - 1] and DOLLAR[at - 1](one) }),
            research = one.research and T.amount(one.research) or '',
        } }
    end
    return T.draw(frame, { name = 'upgrades', notes = notes, caption = frame.args.caption,
        columns = { { id = 'image', head = 'colspan="2" | Name' }, { id = 'name' },
            { id = 'max', head = 'Max Level' }, { id = 'effect', head = 'Description' },
            { id = 'research', head = 'Research Level Required' } }, rows = rows })
end

--- `a`, `a and b`, `a, b and c`.
local function listed(items)
    if #items <= 1 then return items[1] or '' end
    local head = {}
    for at = 1, #items - 1 do head[at] = items[at] end
    return table.concat(head, ', ') .. ' and ' .. items[#items]
end

function p.opponents(frame)
    local notes = T.notes('Data:Minehead Notes')
    local rows = {}
    for _, one in ipairs(data.opponents) do
        -- Keyed by the place in the fight: two opponents are called Brainhead.
        local note = notes.get('opponents', one.order) or {}
        local image = (note.image and note.image ~= '') and note.image or ('minehead_' .. one.name .. '.png')
        -- The column is `picture`, not `image`: a note's `image` names the file,
        -- and a note argument named after a column would replace the whole cell.
        rows[#rows + 1] = { key = one.order, cells = {
            picture = '[[File:' .. image .. '|80px|link=]]',
            intro = 'Your ' .. one.ordinal .. ' opponent ' .. one.title .. ' ' .. one.name,
            -- { is the amount, } the amount as a multiplier, to two places as the
            -- fight screen draws it (1.10x).
            bonus = T.text(one.bonus, { ['{'] = string.format('%.10g', one.amount),
                ['}'] = string.format('%.2f', 1 + one.amount / 100) }),
            -- Below 100 million the screen writes the hit points whole, rounded
            -- (CommaNotation); above, in its notation.
            hp = T.amount(one.hitPoints < 1e8 and math.floor(one.hitPoints + 0.5) or one.hitPoints),
            charges = T.amount(one.depthCharges),
        } }
    end
    local out = T.draw(frame, { name = 'opponents', notes = notes, caption = frame.args.caption,
        columns = { { id = 'picture', head = 'Minehead' }, { id = 'bonus', head = 'Bonus', role = 'long' },
            { id = 'intro', head = 'Introduction', role = 'long' }, { id = 'hp', head = 'Hp' },
            { id = 'charges', head = 'Depth Charges' } }, rows = rows })
    -- Copied out of the data with ipairs: `#` on mw.loadJsonData's tables is 0.
    local lowers = {}
    for _, one in ipairs(data.lowers) do lowers[#lowers + 1] = "''" .. one.name .. "'' (" .. one.system .. ')' end
    if #lowers > 0 then
        out = out .. '\n<small>Depth charges for a new account; ' .. listed(lowers) ..
            ' each remove one.</small>'
    end
    return out
end

return p