-- Draws the Coral Reef, Coral Kid and Dancing Coral tables from the data
-- IdleonWikiBot publishes.
--
-- The data lives at Module:CoralReef/data.json and is written by the bot from
-- the game's own lists. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation. The wiki's own facts (each
-- fish's coral and place, Coral Kid's unlocks and costs, each coral's picture
-- and bonus) live on Data:Coral Reef Notes (see Template:TableNote).
--
-- p.fish     the reef's fish: picture, coral unlocked, place, POW required
-- p.kid      Coral Kid's upgrades: number, effect, unlocked at, cost
-- p.dancing  the Dancing Corals: coral, cost, bonus

local data = mw.loadJsonData('Module:CoralReef/data.json')
local T = require('Module:GameTable')

local p = {}
local notes

local function reader()
    notes = notes or T.notes('Data:Coral Reef Notes')
    return notes
end

function p.fish(frame)
    local rows = {}
    for _, one in ipairs(data.fish) do
        rows[#rows + 1] = { key = tostring(one.index), cells = {
            image = '', coral = '', place = '', pow = T.amount(one.pow),
        } }
    end
    return T.draw(frame, { name = 'fish', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'image', head = ' Fish ' }, { id = 'coral', head = ' Coral Unlocked ' },
            { id = 'place', head = ' Location ' }, { id = 'pow', head = ' POW Required' } }, rows = rows })
end

function p.kid(frame)
    local rows = {}
    for _, one in ipairs(data.kid) do
        rows[#rows + 1] = { key = tostring(one.index + 1), cells = {
            number = tostring(one.index + 1), effect = T.text(one.text), unlock = '', cost = '',
        } }
    end
    return T.draw(frame, { name = 'kid', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'number', head = 'Upgrade #' }, { id = 'effect', head = 'Effect' },
            { id = 'unlock', head = 'Unlocked at' }, { id = 'cost', head = 'Upgrade cost' } }, rows = rows })
end

function p.dancing(frame)
    local rows = {}
    for _, one in ipairs(data.dancing) do
        rows[#rows + 1] = { key = tostring(one.index + 1), cells = {
            coral = '',
            cost = T.amount(one.cost),
            bonus = one.shrine .. '<br>' .. T.text(one.text, { ['{'] = T.perLevel(one.perLevel) }),
        } }
    end
    return T.draw(frame, { name = 'dancing', notes = reader(), caption = frame.args.caption,
        columns = { { id = 'coral', head = 'Coral Type' }, { id = 'cost', head = 'Cost' },
            { id = 'bonus', head = 'Bonus' } }, rows = rows })
end

return p
