-- Draws the Hoops and Darts minigames' upgrades from the data IdleonWikiBot publishes.
--
-- The data lives at Module:Minigames/data.json and is written by the bot from the
-- game's own code. Do not edit that page: the next run replaces it. This module is
-- safe to edit -- it is presentation. The names the wiki gives the upgrades (DMG,
-- COIN, ...) are not the game's and live on Data:Minigames Notes (see
-- Template:TableNote).
--
-- p.hoops  Swishy Hoops' upgrades: the bonus at a level and its cost
-- p.darts  Throwy Darts' upgrades, as p.hoops

local data = mw.loadJsonData('Module:Minigames/data.json')
local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')

local p = {}

-- The screen fills { with the upgrade's level and } with 1 + level / 100: both
-- computed by the row's level box, with the cost of the next level, what was
-- spent to reach it, from the bot's formula.
local function draw(frame, name, list)
    local notes = T.notes('Data:Minigames Notes')
    local rows = {}
    for _, one in ipairs(list) do
        local key = string.format('%d', one.index + 1)
        rows[#rows + 1] = { key = key, cells = {
            name = 'Upgrade ' .. key,
            effect = T.text(one.text, { ['{'] = PerLevel.text({ kind = 'add', per = 1 }),
                ['}'] = PerLevel.text({ kind = 'add', per = 1 }, 'multi') }) ..
                (one.costFormula and T.costs({ formula = one.costFormula, unit = ' points' }) or ''),
        } }
    end
    return T.draw(frame, { name = name, notes = notes, caption = frame.args.caption, rows = rows,
        columns = { { id = 'name', head = 'Bonus' }, { id = 'effect', head = 'Effect' } } })
end

function p.hoops(frame)
    return draw(frame, 'hoops', data.hoops)
end

function p.darts(frame)
    return draw(frame, 'darts', data.darts)
end

return p
